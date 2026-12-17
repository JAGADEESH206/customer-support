"""Chat API routes."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.database.connection import get_db
from app.models.user import User, Customer, Conversation
from app.models.message import Message
from app.schemas.chat import (
    ChatRequest, ChatResponse, MessageResponse,
    ConversationResponse, ConversationCreate
)
from app.services.auth_service import AuthService
from app.services.ticket_service import TicketService
from app.memory.memory_manager import get_memory_manager
from app.utils.logger import get_logger

router = APIRouter(prefix="/chat", tags=["chat"])
logger = get_logger(__name__)


@router.post("/", response_model=ChatResponse)
async def chat_endpoint(
    request: ChatRequest,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Main chat endpoint that handles customer messages."""
    # Initialize memory manager
    memory_manager = get_memory_manager()

    # Get or create conversation
    conv_result = await db.execute(
        select(Conversation).where(
            Conversation.id == request.conversation_id,
            Conversation.customer_id == request.customer_id
        ) if request.conversation_id else select(Conversation)
    )

    conversation = conv_result.scalar_one_or_none()
    if not conversation:
        conversation = Conversation(
            customer_id=request.customer_id,
            title=request.message[:50] if len(request.message) > 50 else request.message,
        )
        db.add(conversation)
        await db.commit()
        await db.refresh(conversation)

    # Create message record
    message = Message(
        conversation_id=conversation.id,
        sender="user",
        content=request.message,
        role="user",
    )
    db.add(message)
    await db.commit()
    await db.refresh(message)

    # 1. Recall relevant memories
    recall_data = await memory_manager.recall_for_chat(
        request.customer_id,
        request.message,
    )

    # 2. Generate agent response
    from app.agents.support_agent import get_support_agent
    support_agent = get_support_agent()

    agent_result = await support_agent.handle_message(
        customer_id=request.customer_id,
        message=request.message,
        conversation_history=recall_data.get("context", ""),
    )

    # 3. Create agent response message
    agent_message = Message(
        conversation_id=conversation.id,
        sender="agent",
        content=agent_result.get("response", ""),
        role="assistant",
        memory_tags=agent_result.get("escalation_signals", []),
    )
    db.add(agent_message)

    # 4. Retain this interaction in memory
    await memory_manager.retain_interaction(
        customer_id=request.customer_id,
        conversation_id=conversation.id,
        messages=[{"content": request.message, "sender": "user"},
                  {"content": agent_result.get("response", ""), "sender": "agent"}],
        outcome="success",
        problem_type=None,
        solution=agent_result.get("response", ""),
    )

    await db.commit()

    # 5. Check for escalation
    ticket_service = TicketService()
    should_create_ticket = (
        agent_result.get("escalation_recommended", False)
        or len(agent_result.get("escalation_signals", [])) > 0
    )

    ticket_id = None
    if should_create_ticket:
        ticket = await ticket_service.create_ticket(
            TicketCreate(
                customer_id=request.customer_id,
                issue=request.message,
                priority="medium",
            ),
            db,
        )
        ticket_id = ticket.id

    return ChatResponse(
        response=agent_result.get("response", ""),
        conversation_id=conversation.id,
        message_id=message.id,
        memory_retained=agent_result.get("memory_used", False),
        suggestions=None,
        ticket_created=bool(ticket_id),
        ticket_id=ticket_id,
        escalation_recommended=bool(agent_result.get("escalation_recommended", False)),
    )


@router.get("/conversations/{customer_id}", response_model=List[ConversationResponse])
async def get_customer_conversations(
    customer_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Get all conversations for a customer."""
    from sqlalchemy import select
    result = await db.execute(
        select(Conversation).where(Conversation.customer_id == customer_id)
        .order_by(Conversation.started_at.desc())
    )
    conversations = result.scalars().all()
    return conversations