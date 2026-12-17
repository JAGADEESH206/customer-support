"""Customer API routes."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.database.connection import get_db
from app.models.user import User, Customer
from app.schemas.auth import CustomerCreate, CustomerResponse
from app.services.customer_service import CustomerService
from app.utils.logger import get_logger

router = APIRouter(prefix="/customers", tags=["customers"])
logger = get_logger(__name__)


@router.post("/", response_model=CustomerResponse, status_code=status.HTTP_201_CREATED)
async def create_customer(
    customer_in: CustomerCreate,
    db: AsyncSession = Depends(get_db),
):
    """Create a new customer."""
    service = CustomerService()
    customer = await service.create_customer(customer_in, db)
    return customer


@router.get("/", response_model=List[CustomerResponse])
async def list_customers(
    skip: int = 0,
    limit: int = 100,
    db: AsyncSession = Depends(get_db),
):
    """List all customers."""
    service = CustomerService()
    customers = await service.get_customers(db, skip, limit)
    return customers


@router.get("/{customer_id}", response_model=CustomerResponse)
async def get_customer(
    customer_id: int,
    db: AsyncSession = Depends(get_db),
):
    """Get a customer by ID."""
    service = CustomerService()
    customer = await service.get_customer(customer_id, db)
    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")
    return customer


@router.put("/{customer_id}", response_model=CustomerResponse)
async def update_customer(
    customer_id: int,
    customer_data: dict,
    db: AsyncSession = Depends(get_db),
):
    """Update a customer."""
    service = CustomerService()
    customer = await service.update_customer(customer_id, customer_data, db)
    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")
    return customer


@router.delete("/{customer_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_customer(
    customer_id: int,
    db: AsyncSession = Depends(get_db),
):
    """Delete a customer."""
    from sqlalchemy import delete as sa_delete
    await db.execute(sa_delete(Customer).where(Customer.id == customer_id))
    await db.commit()