"""Analytics service - tracks metrics and generates insights."""

from typing import List, Optional, Dict, Any
from datetime import datetime, timedelta
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func

from app.models.ticket import TicketStatus, TicketPriority
from app.models.resolution import Resolution
from app.models.message import Message
from app.models.conversation import Conversation
from app.utils.logger import get_logger

logger = get_logger(__name__)


class AnalyticsService:
    """Service for analytics and metrics tracking."""

    async def get_ticket_metrics(
        self,
        db: AsyncSession,
        from_date: Optional[datetime] = None,
        to_date: Optional[datetime] = None,
    ) -> Dict[str, Any]:
        """Get ticket metrics within date range."""
        from_date_sql = from_date or datetime.utcnow() - timedelta(days=30)
        to_date_sql = to_date or datetime.utcnow()

        # Total tickets
        total_result = await db.execute(
            select(func.count(Ticket.id))
            .where(Ticket.created_at >= from_date_sql)
            .where(Ticket.created_at <= to_date_sql)
        )
        total_tickets = total_result.scalar() or 0

        # Status breakdown
        status_result = await db.execute(
            select(Ticket.status, func.count(Ticket.id))
            .where(Ticket.created_at >= from_date_sql)
            .where(Ticket.created_at <= to_date_sql)
            .group_by(Ticket.status)
        )
        status_breakdown = {row[0]: row[1] for row in status_result.all()}

        # Priority breakdown
        priority_result = await db.execute(
            select(Ticket.priority, func.count(Ticket.id))
            .where(Ticket.created_at >= from_date_sql)
            .where(Ticket.created_at <= to_date_sql)
            .group_by(Ticket.priority)
        )
        priority_breakdown = {row[0]: row[1] for row in priority_result.all()}

        # Average resolution time (if resolved)
        avg_result = await db.execute(
            select(func.avg(Ticket.resolved_at - Ticket.created_at))
            .where(Ticket.resolved_at.isnot(None))
            .where(Ticket.created_at >= from_date_sql)
            .where(Ticket.created_at <= to_date_sql)
        )
        avg_resolution_time = round(float(avg_result.scalar()) / 3600, 2) if avg_result.scalar() else None

        return {
            "total_tickets": total_tickets,
            "status_breakdown": status_breakdown,
            "priority_breakdown": priority_breakdown,
            "avg_resolution_hours": avg_resolution_time,
            "period": {
                "from": from_date_sql.isoformat(),
                "to": to_date_sql.isoformat(),
            },
        }

    async def get_customer_metrics(
        self,
        db: AsyncSession,
        customer_id: int,
    ) -> Dict[str, Any]:
        """Get metrics for a specific customer."""
        # Get customer's tickets
        ticket_result = await db.execute(
            select(Ticket)
            .where(Ticket.customer_id == customer_id)
        )
        tickets = ticket_result.scalars().all()

        # Calculate metrics
        total_tickets = len(tickets)
        resolved_tickets = [t for t in tickets if t.status == TicketStatus.RESOLVED]
        escalated_tickets = [t for t in tickets if t.status == TicketStatus.ESCALATED]

        resolution_rate = len(resolved_tickets) / total_tickets if total_tickets > 0 else 0

        # Recent activity
        recent_conversations = await self._get_recent_conversations(db, customer_id)

        return {
            "customer_id": customer_id,
            "total_tickets": total_tickets,
            "resolution_rate": round(resolution_rate, 2),
            "escalated_tickets": len(escalated_tickets),
            "recent_conversations": len(recent_conversations),
        }

    async def _get_recent_conversations(
        self,
        db: AsyncSession,
        customer_id: int,
    ) -> List[Dict[str, Any]]:
        """Get recent conversation data for a customer."""
        from sqlalchemy import select
        result = await db.execute(
            select(Conversation)
            .where(Conversation.customer_id == customer_id)
            .order_by(Conversation.started_at.desc())
            .limit(5)
        )
        conversations = result.scalars().all()
        return [
            {
                "id": conv.id,
                "started_at": conv.started_at.isoformat() if conv.started_at else None,
            }
            for conv in conversations
        ]