"""Ticket schemas."""

from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel


class TicketBase(BaseModel):
    """Base ticket schema."""

    issue: str
    description: Optional[str] = None
    priority: str = "medium"


class TicketCreate(TicketBase):
    """Ticket creation schema."""

    customer_id: int


class TicketUpdate(BaseModel):
    """Ticket update schema."""

    status: Optional[str] = None
    priority: Optional[str] = None
    agent_id: Optional[int] = None


class ResolutionBase(BaseModel):
    """Base resolution schema."""

    solution: str
    resolution_type: str = "agent"
    agent_notes: Optional[str] = None


class ResolutionCreate(ResolutionBase):
    """Resolution creation schema."""

    ticket_id: int


class TicketResponse(BaseModel):
    """Ticket response schema."""

    id: int
    customer_id: int
    issue: str
    description: Optional[str] = None
    priority: str
    status: str
    created_at: datetime
    updated_at: datetime
    resolved_at: Optional[datetime] = None
    resolution_count: int = 0

    class Config:
        from_attributes = True


class ResolutionResponse(BaseModel):
    """Resolution response schema."""

    id: int
    ticket_id: int
    solution: str
    success: int
    resolution_type: str
    agent_notes: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True