"""Ticket model for support ticket management."""

from datetime import datetime
from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, Enum
from sqlalchemy.orm import relationship
from app.database.base import Base


class TicketStatus:
    """Ticket status constants."""

    OPEN = "open"
    IN_PROGRESS = "in_progress"
    RESOLVED = "resolved"
    ESCALATED = "escalated"
    CLOSED = "closed"


class TicketPriority:
    """Ticket priority constants."""

    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    URGENT = "urgent"


class Ticket(Base):
    """Support ticket model."""

    __tablename__ = "tickets"

    id = Column(Integer, primary_key=True, index=True)
    customer_id = Column(Integer, ForeignKey("customers.id"), nullable=False)
    agent_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    conversation_id = Column(Integer, ForeignKey("conversations.id"), nullable=True)

    issue = Column(String, nullable=False)
    description = Column(Text, nullable=True)
    priority = Column(String, default=TicketPriority.MEDIUM, nullable=False)
    status = Column(String, default=TicketStatus.OPEN, nullable=False)

    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    resolved_at = Column(DateTime, nullable=True)

    # Relationships
    customer = relationship("Customer", back_populates="tickets")
    agent = relationship("User", back_populates="tickets")
    conversation = relationship("Conversation")
    resolutions = relationship("Resolution", back_populates="ticket")


class Resolution(Base):
    """Resolution model for ticket resolutions."""

    __tablename__ = "resolutions"

    id = Column(Integer, primary_key=True, index=True)
    ticket_id = Column(Integer, ForeignKey("tickets.id"), nullable=False)
    solution = Column(Text, nullable=False)
    success = Column(Integer, default=1)  # 1 = successful, 0 = failed
    resolution_type = Column(String, default="agent")  # "agent", "customer", "knowledge_base"
    agent_notes = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    ticket = relationship("Ticket", back_populates="resolutions")