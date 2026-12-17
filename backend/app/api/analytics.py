"""Analytics API routes."""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.connection import get_db
from app.services.analytics_service import AnalyticsService
from app.schemas.chat import ChatResponse
from app.utils.logger import get_logger

router = APIRouter(prefix="/analytics", tags=["analytics"])
logger = get_logger(__name__)


@router.post("/ticket-metrics", response_model=dict)
async def get_ticket_metrics(
    from_date: str = None,
    to_date: str = None,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Get ticket metrics within date range."""
    analytics = AnalyticsService()
    from datetime import datetime

    dt_from = datetime.fromisoformat(from_date) if from_date else None
    dt_to = datetime.fromisoformat(to_date) if to_date else None

    metrics = await analytics.get_ticket_metrics(db, dt_from, dt_to)
    return metrics


@router.post("/customer-metrics/{customer_id}", response_model=dict)
async def get_customer_analytics(
    customer_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Get metrics for a specific customer."""
    analytics = AnalyticsService()
    metrics = await analytics.get_customer_metrics(db, customer_id)
    return metrics