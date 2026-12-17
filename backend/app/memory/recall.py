"""Memory recall module - retrieves relevant memories from Hindsight."""

from typing import List, Dict, Any, Optional
from datetime import datetime

from app.memory.hindsight_client import HindsightClient
from app.utils.logger import get_logger

logger = get_logger(__name__)


class MemoryRecaller:
    """Handles retrieving memories using Hindsight."""

    def __init__(self, hindsight_client: HindsightClient):
        self.client = hindsight_client

    async def recall_customer_history(
        self,
        customer_id: str,
        limit: int = 20,
    ) -> List[Dict[str, Any]]:
        """Recall a customer's complete history."""
        return await self.client.retrieve_memory(customer_id, limit=limit)

    async def recall_similar_problems(
        self,
        customer_id: str,
        current_problem: str,
        limit: int = 5,
    ) -> List[Dict[str, Any]]:
        """Recall similar problems the customer had before."""
        memories = await self.client.search_memories(
            customer_id=customer_id,
            query=current_problem,
            limit=limit,
        )
        # Filter for problem_solution type memories
        return [
            m for m in memories
            if m.get("metadata", {}).get("type") == "problem_solution"
        ]

    async def recall_preferences(
        self,
        customer_id: str,
    ) -> List[Dict[str, Any]]:
        """Recall customer preferences."""
        memories = await self.client.retrieve_memory(
            customer_id,
            limit=50,
        )
        return [
            m for m in memories
            if m.get("metadata", {}).get("type") == "preference"
        ]

    async def recall_resolved_issues(
        self,
        customer_id: str,
        category: Optional[str] = None,
        limit: int = 10,
    ) -> List[Dict[str, Any]]:
        """Recall previously resolved issues."""
        memories = await self.client.retrieve_memory(
            customer_id,
            limit=limit,
        )
        resolved = [
            m for m in memories
            if m.get("metadata", {}).get("type") == "resolved_issue"
        ]
        if category:
            resolved = [
                m for m in resolved
                if m.get("metadata", {}).get("issue_category") == category
            ]
        return resolved

    async def build_customer_context(
        self,
        customer_id: str,
        current_message: Optional[str] = None,
    ) -> str:
        """Build a comprehensive context string from customer memories."""
        context_parts = []

        # Get history
        history = await self.recall_customer_history(customer_id, limit=10)
        if history:
            context_parts.append("=== Customer History ===")
            for memory in history[:5]:
                context_parts.append(f"- {memory.get('key', 'unknown')}: {str(memory.get('value', ''))[:200]}")

        # Get preferences
        preferences = await self.recall_preferences(customer_id)
        if preferences:
            context_parts.append("\n=== Customer Preferences ===")
            for pref in preferences:
                value = pref.get("value", {})
                context_parts.append(f"- {value.get('preference_type', 'unknown')}: {value.get('value', '')}")

        # If there's a current message, find similar past problems
        if current_message:
            similar = await self.recall_similar_problems(customer_id, current_message)
            if similar:
                context_parts.append("\n=== Similar Past Problems ===")
                for prob in similar[:3]:
                    value = prob.get("value", {})
                    context_parts.append(
                        f"- Problem: {value.get('problem_description', '')[:150]}\n"
                        f"  Solution: {value.get('solution', '')[:150]}\n"
                        f"  Success: {value.get('success', '')}"
                    )

        return "\n".join(context_parts) if context_parts else ""


# Singleton instance
_recaller: Optional[MemoryRecaller] = None


def get_recaller(hindsight_client=None) -> MemoryRecaller:
    """Get or create the memory recaller instance."""
    global _recaller
    if _recaller is None:
        _recaller = MemoryRecaller(hindsight_client)
    return _recaller