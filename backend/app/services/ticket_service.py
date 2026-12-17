"""Ticket service - handles ticket operations."""

from typing import List, Optional, Dict, Any
from datetime import datetime
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, insert, update

from app.models.ticket import Ticket, TicketStatus, TicketPriority, Resolution
from app.models.knowledge_base import KnowledgeBase
from app.schemas.ticket import (
    TicketCreate, TicketUpdate, TicketResponse,
    ResolutionCreate, ResolutionResponse
)
from app.utils.logger import get_logger

logger = get_logger(__name__)


class TicketService:
    """Service for ticket operations."""

    async def create_ticket(
        self,
        ticket_in: TicketCreate,
        db: AsyncSession,
    ) -> Ticket:
        """Create a new support ticket."""
        ticket = Ticket(
            customer_id=ticket_in.customer_id,
            agent_id=None,  # Will be assigned later
            issue=ticket_in.issue,
            description=ticket_in.description,
            priority=ticket_in.priority,
        )
        db.add(ticket)
        await db.commit()
        await db.refresh(ticket)
        return ticket

    async def get_ticket(
        self,
        ticket_id: int,
        db: AsyncSession,
    ) -> Optional[Ticket]:
        """Get a ticket by ID."""
        result = await db.execute(
            select(Ticket).where(Ticket.id == ticket_id)
        )
        return result.scalar_one_or_none()

    async def list_customer_tickets(
        self,
        customer_id: int,
        db: AsyncSession,
        skip: int = 0,
        limit: int = 50,
    ) -> List[Ticket]:
        """Get all tickets for a customer."""
        result = await db.execute(
            select(Ticket).where(Ticket.customer_id == customer_id)
            .offset(skip).limit(limit)
        )
        return result.scalars().all()

    async def update_ticket(
        self,
        ticket_id: int,
        update_in: TicketUpdate,
        db: AsyncSession,
    ) -> Optional[Ticket]:
        """Update a ticket."""
        result = await db.execute(
            select(Ticket).where(Ticket.id == ticket_id)
        )
        ticket = result.scalar_one_or_none()

        if not ticket:
            return None

        for field, value in update_in.dict(exclude_unset=True).items():
            setattr(ticket, field, value)

        db.add(ticket)
        await db.commit()
        await db.refresh(ticket)
        return ticket

    async def add_resolution(
        self,
        resolution_in: ResolutionCreate,
        db: AsyncSession,
    ) -> Resolution:
        """Add a resolution to a ticket."""
        resolution = Resolution(
            ticket_id=resolution_in.ticket_id,
            solution=resolution_in.solution,
            resolution_type=resolution_in.resolution_type,
            agent_notes=resolution_in.agent_notes,
        )
        db.add(resolution)
        await db.commit()
        await db.refresh(resolution)

        # Also update ticket resolution count and timestamp
        await self._update_resolution_counts(ticket_id=resolution_in.ticket_id, db=db)

        return resolution

    async def _update_resolution_counts(
        self,
        ticket_id: int,
        db: AsyncSession,
    ) -> None:
        """Update ticket resolution success/failure counts."""
        # Count total resolutions
        from sqlalchemy import func
        result = await db.execute(
            select(Resolution).where(Resolution.ticket_id == ticket_id)
        )
        resolutions = result.scalars().all()

        # Count success vs failures
        total = len(resolutions)
        if total == 0:
            return

        success_count = sum(1 for r in resolutions if r.success)
        success_rate = success_count / total if total > 0 else 0

        # Update ticket
        from sqlalchemy import update
        await db.execute(
            update(Ticket)
            .where(Ticket.id == ticket_id)
            .values(
                resolved_at=datetime.utcnow() if success_count > 0 else None,
            )
        )
        await db.commit()

    async def resolve_ticket(
        self,
        ticket_id: int,
        solution: str,
        success: bool,
        db: AsyncSession,
    ) -> Dict[str, Any]:
        """Mark a ticket as resolved and record solution."""
        # Add resolution
        await self.add_resolution(
            ResolutionCreate(
                ticket_id=ticket_id,
                solution=solution,
                resolution_type="agent" if success else "customer",
            ),
            db,
        )

        # Update ticket status
        result = await db.execute(
            update(Ticket)
            .where(Ticket.id == ticket_id)
            .values(
                status=TicketStatus.RESOLVED if success else TicketStatus.ESCALATED,
                resolved_at=datetime.utcnow() if success else None,
            )
        )
        await db.commit()

        ticket = await self.get_ticket(ticket_id, db)

        return {
            "ticket_id": ticket_id,
            "status": ticket.status,
            "resolved": ticket.resolved_at is not None,
            "solution_success": success,
        }

    async def get_resolutions(
        self,
        ticket_id: int,
        db: AsyncSession,
    ) -> List[ResolutionResponse]:
        """Get all resolutions for a ticket."""
        result = await db.execute(
            select(Resolution).where(Resolution.ticket_id == ticket_id)
        )
        return result.scalars().all()