"""Hindsight client for memory management."""

import asyncio
from typing import Optional, Dict, Any, List
import httpx

from app.config import settings
from app.utils.logger import get_logger

logger = get_logger(__name__)


class HindsightClient:
    """Client for interacting with Hindsight memory API."""

    def __init__(self, api_key: str, api_url: str, project_id: str):
        self.api_key = api_key
        self.api_url = api_url.rstrip("/")
        self.project_id = project_id
        self.client = httpx.AsyncClient(
            timeout=30.0,
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
            }
        )

    async def close(self) -> None:
        """Close the HTTP client."""
        await self.client.aclose()

    async def store_memory(
        self,
        customer_id: str,
        key: str,
        value: Dict[str, Any],
        metadata: Optional[Dict[str, Any]] = None,
    ) -> bool:
        """Store a memory in Hindsight."""
        try:
            memory_data = {
                "project_id": self.project_id,
                "customer_id": customer_id,
                "key": key,
                "value": value,
                "metadata": metadata or {},
            }
            response = await self.client.post(
                f"{self.api_url}/memories",
                json=memory_data,
            )
            response.raise_for_status()
            logger.info(f"Stored memory for customer {customer_id}: {key}")
            return True
        except Exception as e:
            logger.error(f"Failed to store memory: {e}")
            return False

    async def retrieve_memory(
        self,
        customer_id: str,
        key: Optional[str] = None,
        limit: int = 10,
    ) -> List[Dict[str, Any]]:
        """Retrieve memories for a customer."""
        try:
            params = {
                "project_id": self.project_id,
                "customer_id": customer_id,
                "limit": limit,
            }
            if key:
                params["key"] = key

            response = await self.client.get(
                f"{self.api_url}/memories",
                params=params,
            )
            response.raise_for_status()
            result = response.json()
            memories = result.get("memories", [])
            logger.info(f"Retrieved {len(memories)} memories for customer {customer_id}")
            return memories
        except Exception as e:
            logger.error(f"Failed to retrieve memory: {e}")
            return []

    async def search_memories(
        self,
        customer_id: str,
        query: str,
        limit: int = 10,
    ) -> List[Dict[str, Any]]:
        """Search memories with semantic similarity."""
        try:
            params = {
                "project_id": self.project_id,
                "customer_id": customer_id,
                "query": query,
                "limit": limit,
            }
            response = await self.client.post(
                f"{self.api_url}/memories/search",
                json=params,
            )
            response.raise_for_status()
            result = response.json()
            memories = result.get("results", [])
            return memories
        except Exception as e:
            logger.error(f"Failed to search memories: {e}")
            return []

    async def delete_memory(self, memory_id: str) -> bool:
        """Delete a specific memory."""
        try:
            response = await self.client.delete(
                f"{self.api_url}/memories/{memory_id}",
                params={"project_id": self.project_id},
            )
            response.raise_for_status()
            return True
        except Exception as e:
            logger.error(f"Failed to delete memory: {e}")
            return False

    async def list_customer_memories(self, customer_id: str) -> List[Dict[str, Any]]:
        """List all memories for a customer."""
        return await self.retrieve_memory(customer_id)


# Global client instance
_hindsight_client: Optional[HindsightClient] = None


def get_hindsight_client() -> HindsightClient:
    """Get or create the global Hindsight client."""
    global _hindsight_client
    if _hindsight_client is None:
        _hindsight_client = HindsightClient(
            api_key=settings.hindsight_api_key,
            api_url=settings.hindsight_api_url,
            project_id=settings.hindsight_project_id,
        )
    return _hindsight_client