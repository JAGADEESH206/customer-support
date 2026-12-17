"""Customer service - handles customer data operations."""

from typing import List, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, insert, update

from app.models.user import Customer
from app.schemas.auth import CustomerCreate
from app.utils.logger import get_logger

logger = get_logger(__name__)


class CustomerService:
    """Service for customer operations."""

    async def get_customer(
        self,
        customer_id: int,
        db: AsyncSession,
    ) -> Optional[Customer]:
        """Get a customer by ID."""
        result = await db.execute(
            select(Customer).where(Customer.id == customer_id)
        )
        return result.scalar_one_or_none()

    async def get_customers(
        self,
        db: AsyncSession,
        skip: int = 0,
        limit: int = 100,
    ) -> List[Customer]:
        """Get all customers with pagination."""
        result = await db.execute(
            select(Customer).offset(skip).limit(limit)
        )
        return result.scalars().all()

    async def create_customer(
        self,
        customer_in: CustomerCreate,
        db: AsyncSession,
    ) -> Customer:
        """Create a new customer."""
        customer = Customer(
            name=customer_in.name,
            email=customer_in.email,
            phone=customer_in.phone,
            company=customer_in.company,
        )
        db.add(customer)
        await db.commit()
        await db.refresh(customer)
        logger.info(f"Created customer {customer.id}: {customer_in.name}")
        return customer

    async def update_customer(
        self,
        customer_id: int,
        customer_in: dict,
        db: AsyncSession,
    ) -> Optional[Customer]:
        """Update a customer."""
        result = await db.execute(
            select(Customer).where(Customer.id == customer_id)
        )
        customer = result.scalar_one_or_none()

        if not customer:
            return None

        for field, value in customer_in.items():
            if hasattr(customer, field):
                setattr(customer, field, value)

        db.add(customer)
        await db.commit()
        await db.refresh(customer)
        return customer

    async def search_customers(
        self,
        query: str,
        db: AsyncSession,
        limit: int = 50,
    ) -> List[Customer]:
        """Search customers by name or email."""
        search_pattern = f"%{query}%"
        result = await db.execute(
            select(Customer).where(
                (Customer.name.ilike(search_pattern)) |
                (Customer.email.ilike(search_pattern))
            ).limit(limit)
        )
        return result.scalars().all()