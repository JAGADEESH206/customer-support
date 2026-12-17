"""Memory retention module - stores important information in Hindsight."""

import json
from datetime import datetime
from typing import Dict, Any, Optional

from hindsight import Client as HindsightClient

from app.config import settings
from app.utils.logger import get_logger

logger = get_logger(__name__)


class MemoryRetainer:
    """Handles storing memories using Hindsight."""

    def __init__(self, hindsight_client: HindsightClient):
        self.client = hindsight_client

    async def retain_conversation(
        self,
        customer_id: str,
        conversation_id: int,
        messages: list,
        outcome: str = "success",
    ) -> bool:
        """Store a conversation as memory."""
        try:
            memory_key = f"conversation_{conversation_id}"
            memory_value = {
                "conversation_id": conversation_id,
                "customer_id": customer_id,
                "timestamp": datetime.utcnow().isoformat(),
                "messages": messages,
                "outcome": outcome,
            }

            success = await self.client.store_memory(
                customer_id=customer_id,
                key=memory_key,
                value=memory_value,
                metadata={
                    "type": "conversation",
                    "outcome": outcome,
                    "timestamp": datetime.utcnow().isoformat(),
                },
            )
            return success
        except Exception as e:
            logger.error(f"Failed to retain conversation: {e}")
            return False

    async def retain_problem_solution(
        self,
        customer_id: str,
        problem_type: str,
        problem_description: str,
        solution: str,
        success: bool,
    ) -> bool:
        """Store a problem-solution pair."""
        try:
            memory_key = f"problem_solution_{problem_type}"
            memory_value = {
                "problem_type": problem_type,
                "problem_description": problem_description,
                "solution": solution,
                "success": success,
                "timestamp": datetime.utcnow().isoformat(),
            }

            success = await self.client.store_memory(
                customer_id=customer_id,
                key=memory_key,
                value=memory_value,
                metadata={
                    "type": "problem_solution",
                    "problem_type": problem_type,
                    "success": success,
                },
            )
            return success
        except Exception as e:
            logger.error(f"Failed to retain problem solution: {e}")
            return False

    async def retain_preference(
        self,
        customer_id: str,
        preference_type: str,
        value: Any,
    ) -> bool:
        """Store a customer preference."""
        try:
            memory_key = f"preference_{preference_type}"
            memory_value = {
                "preference_type": preference_type,
                "value": value,
                "timestamp": datetime.utcnow().isoformat(),
            }

            success = await self.client.store_memory(
                customer_id=customer_id,
                key=memory_key,
                value=memory_value,
                metadata={
                    "type": "preference",
                    "preference_type": preference_type,
                },
            )
            return success
        except Exception as e:
            logger.error(f"Failed to retain preference: {e}")
            return False

    async def retain_resolved_issue(
        self,
        customer_id: str,
        issue_category: str,
        resolution_summary: str,
        ticket_id: Optional[int] = None,
    ) -> bool:
        """Store a resolved issue for future reference."""
        try:
            memory_key = f"resolved_issue_{issue_category}"
            memory_value = {
                "issue_category": issue_category,
                "resolution_summary": resolution_summary,
                "ticket_id": ticket_id,
                "timestamp": datetime.utcnow().isoformat(),
            }

            success = await self.client.store_memory(
                customer_id=customer_id,
                key=memory_key,
                value=memory_value,
                metadata={
                    "type": "resolved_issue",
                    "issue_category": issue_category,
                },
            )
            return success
        except Exception as e:
            logger.error(f"Failed to retain resolved issue: {e}")
            return False


# Singleton instance
_retainer: Optional[MemoryRetainer] = None


def get_retainer(hindsight_client=None) -> MemoryRetainer:
    """Get or create the memory retainer instance."""
    global _retainer
    if _retainer is None:
        _retainer = MemoryRetainer(hindsight_client)
    return _retainer