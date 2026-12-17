"""Database initialization module."""

import asyncio
from sqlalchemy.ext.asyncio import AsyncEngine
from sqlalchemy import text

from app.database.connection import engine
from app.database.base import Base


async def init_db() -> None:
    """Initialize database tables."""
    async with engine.begin() as conn:
        # Create all tables
        await conn.run_sync(Base.metadata.create_all)


async def close_db() -> None:
    """Close database connections."""
    await engine.dispose()


if __name__ == "__main__":
    asyncio.run(init_db())