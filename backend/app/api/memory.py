"""Memory API routes."""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.connection import get_db
from app.memory.memory_manager import get_memory_manager
from app.schemas.chat import ChatResponse
from app.utils.logger import get_logger

router = APIRouter(prefix="/memory", tags=["memory"])
logger = get_logger(__name__)


@router.get("/customer/{customer_id}", response_model=ChatResponse)
async def get_customer_memory(
    customer_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Get customer memory context."""
    memory_manager = get_memory_manager()

    # Build customer context from memories
    recall_data = await memory_manager.recall_for_chat(customer_id, "")

    # Also get insights
    insights_data = await memory_manager.get_customer_insights(customer_id)

    return {
        "customer_id": customer_id,
        "memory_context": recall_data.get("context", "No memory history"),
        "similar_problems": len(recall_data.get("similar_problems", [])),
        "preferences": len(recall_data.get("preferences", [])),
        "total_memories": recall_data.get("has_memory", False),
        "insights": insights_data.get("summary", "No insights available"),
        "recurring_issues": [
            r["issue"] for r in insights_data.get("recurring_issues", [])
        ],
    }


@router.post("/retain-interaction", response_model=dict)
async def retain_interaction(
    customer_id: int,
    conversation_id: int,
    messages: list,
    outcome: str = "success",
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Retain an interaction in memory."""
    memory_manager = get_memory_manager()

    result = await memory_manager.retain_interaction(
        customer_id=customer_id,
        conversation_id=conversation_id,
        messages=messages,
        outcome=outcome,
    )

    return {
        "customer_id": customer_id,
        "interaction_id": conversation_id,
        "retained": True,
        "details": result,
    }


@router.get("/insights/{customer_id}", response_model=dict)
async def get_customer_insights(
    customer_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Get comprehensive insights about a customer."""
    memory_manager = get_memory_manager()

    insights = await memory_manager.get_customer_insights(customer_id)

    return {
        "customer_id": customer_id,
        "summary": insights.get("summary", "No insights"),
        "patterns": insights.get("patterns", {}),
        "journey_length": insights.get("journey", {}).get("total_events", 0),
        "recurring_issues": len(insights.get("recurring_issues", [])),
        "total_memories": insights.get("total_memories", 0),
    }