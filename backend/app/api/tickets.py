"""Ticket API routes."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.connection import get_db
from app.models.ticket import TicketStatus, TicketPriority
from app.schemas.ticket import (
    TicketCreate, TicketUpdate, TicketResponse,
    ResolutionCreate, ResolutionResponse
)
from app.services.ticket_service import TicketService
from app.utils.logger import get_logger

router = APIRouter(prefix="/tickets", tags=["tickets"])
logger = get_logger(__name__)


@router.post("/", response_model=TicketResponse, status_code=status.HTTP_201_CREATED)
async def create_ticket(
    ticket_in: TicketCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Create a new support ticket."""
    service = TicketService()
    ticket = await service.create_ticket(ticket_in, db)
    return ticket


@router.get("/{ticket_id}", response_model=TicketResponse)
async def get_ticket(
    ticket_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Get a ticket by ID."""
    service = TicketService()
    ticket = await service.get_ticket(ticket_id, db)
    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")
    return ticket


@router.get("/customer/{customer_id}", response_model=List[TicketResponse])
async def list_customer_tickets(
    customer_id: int,
    skip: int = 0,
    limit: int = 50,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """List all tickets for a customer."""
    service = TicketService()
    tickets = await service.list_customer_tickets(customer_id, skip, limit, db)
    return tickets


@router.put("/{ticket_id}", response_model=TicketResponse)
async def update_ticket(
    ticket_id: int,
    ticket_update: TicketUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Update a ticket."""
    service = TicketService()
    ticket = await service.update_ticket(ticket_id, ticket_update, db)
    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")
    return ticket


@router.post("/{ticket_id}/resolve", response_model=dict)
async def resolve_ticket(
    ticket_id: int,
    solution: str,
    success: bool = True,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Resolve a ticket and record solution."""
    service = TicketService()
    result = await service.resolve_ticket(ticket_id, solution, success, db)
    return result


@router.get("/{ticket_id}/resolutions", response_model=List[ResolutionResponse])
async def get_ticket_resolutions(
    ticket_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Get all resolutions for a ticket."""
    service = TicketService()
    resolutions = await service.get_resolutions(ticket_id, db)
    return resolutions


@router.get("/statistics", response_model=dict)
async def get_ticket_statistics(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Get ticket statistics."""
    service = TicketService()
    from app.services.analytics_service import AnalyticsService
    analytics = AnalyticsService()

    # Overall metrics
    metrics = await analytics.get_ticket_metrics(db)

    # Per-priority breakdown
    priority_result = await db.execute(
        select(TicketPriority, func.count(Ticket.id))
        .group_by(Ticket.priority)
    )
    priority_stats = {row[0]: row[1] for row in priority_result.all()}

    # Per-status breakdown
    status_result = await db.execute(
        select(TicketStatus, func.count(Ticket.id))
        .group_by(Ticket.status)
    )
    status_stats = {row[0]: row[1] for row in status_result.all()}

    return {
        "period": metrics.get("period", {}),
        "total_tickets": metrics.get("total_tickets", 0),
        "status_distribution": status_stats,
        "priority_distribution": priority_stats,
        "avg_resolution_hours": metrics.get("avg_resolution_hours"),
    }