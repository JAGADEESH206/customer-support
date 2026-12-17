"""Chat schemas."""

from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel


class MessageBase(BaseModel):
    """Base message schema."""

    content: str
    sender: str  # "user", "agent", "system"


class MessageCreate(MessageBase):
    """Message creation schema."""

    conversation_id: int


class MessageResponse(BaseModel):
    """Message response schema."""

    id: int
    conversation_id: int
    content: str
    sender: str
    role: str
    created_at: datetime
    memory_tags: Optional[List[str]] = None

    class Config:
        from_attributes = True


class ConversationBase(BaseModel):
    """Base conversation schema."""

    title: Optional[str] = None


class ConversationCreate(ConversationBase):
    """Conversation creation schema."""

    customer_id: int


class ConversationResponse(BaseModel):
    """Conversation response schema."""

    id: int
    customer_id: int
    title: Optional[str]
    started_at: datetime
    ended_at: Optional[datetime]
    is_active: bool
    message_count: int = 0

    class Config:
        from_attributes = True


class ChatRequest(BaseModel):
    """Chat request schema."""

    customer_id: int
    message: str
    conversation_id: Optional[int] = None


class ChatResponse(BaseModel):
    """Chat response schema."""

    response: str
    conversation_id: int
    message_id: int
    memory_retained: bool = False
    suggestions: Optional[List[str]] = None