"""Memory manager - coordinates all memory operations."""

from typing import Dict, Any, Optional, List

from app.memory.retain import MemoryRetainer, get_retainer
from app.memory.recall import MemoryRecaller, get_recaller
from app.memory.reflect import MemoryReflector, get_reflector
from app.utils.logger import get_logger

logger = get_logger(__name__)


class MemoryManager:
    """Coordinates retain, recall, and reflect operations."""

    def __init__(self):
        self.retainer: MemoryRetainer = None
        self.recaller: MemoryRecaller = None
        self.reflector: MemoryReflector = None

    def initialize(
        self,
        hindsight_client,
        llm_service=None,
    ) -> None:
        """Initialize memory components."""
        self.retainer = get_retainer(hindsight_client)
        self.recaller = get_recaller(hindsight_client)
        self.reflector = get_reflector(llm_service)
        logger.info("Memory manager initialized")

    async def recall_for_chat(
        self,
        customer_id: str,
        current_message: str,
    ) -> Dict[str, Any]:
        """Recall all relevant context for a chat interaction."""
        context = await self.recaller.build_customer_context(
            customer_id, current_message
        )
        similar_problems = await self.recaller.recall_similar_problems(
            customer_id, current_message
        )
        preferences = await self.recaller.recall_preferences(customer_id)

        return {
            "context": context,
            "similar_problems": similar_problems,
            "preferences": preferences,
            "has_memory": bool(context),
        }

    async def retain_interaction(
        self,
        customer_id: str,
        conversation_id: int,
        messages: List[Dict[str, Any]],
        outcome: str = "success",
        problem_type: Optional[str] = None,
        solution: Optional[str] = None,
    ) -> Dict[str, bool]:
        """Retain all relevant information from an interaction."""
        results = {}

        # Store the conversation
        results["conversation"] = await self.retainer.retain_conversation(
            customer_id, conversation_id, messages, outcome
        )

        # Store the problem-solution pair if available
        if problem_type and solution:
            results["problem_solution"] = await self.retainer.retain_problem_solution(
                customer_id,
                problem_type,
                messages[-2]["content"] if len(messages) >= 2 else "",
                solution,
                outcome == "success",
            )

        return results

    async def get_customer_insights(
        self,
        customer_id: str,
    ) -> Dict[str, Any]:
        """Get comprehensive insights about a customer."""
        memories = await self.recaller.recall_customer_history(customer_id, limit=100)

        patterns = self.reflector.analyze_problem_patterns(memories)
        journey = self.reflector.analyze_customer_journey(memories)
        recurring = self.reflector.identify_recurring_issues(memories)
        summary = await self.reflector.generate_insight_summary(customer_id, memories)

        return {
            "customer_id": customer_id,
            "summary": summary,
            "patterns": patterns,
            "journey": journey,
            "recurring_issues": recurring,
            "total_memories": len(memories),
        }

    async def detect_escalation_signal(
        self,
        customer_id: str,
        current_message: str,
    ) -> Dict[str, Any]:
        """Detect if the current situation warrants escalation."""
        recurring = await self.recaller.recall_resolved_issues(customer_id)
        similar = await self.recaller.recall_similar_problems(
            customer_id, current_message
        )

        # Escalation signals
        signals = []

        # Multiple failed resolution attempts
        failed_attempts = [
            m for m in similar
            if not m.get("value", {}).get("success", True)
        ]
        if len(failed_attempts) >= 2:
            signals.append("multiple_failed_attempts")

        # Same issue recurring
        issue_keys = [m.get("key", "") for m in similar]
        if len(issue_keys) != len(set(issue_keys)):
            signals.append("recurring_issue")

        return {
            "should_escalate": len(signals) > 0,
            "signals": signals,
            "failed_attempt_count": len(failed_attempts),
        }


# Global memory manager instance
memory_manager = MemoryManager()


def get_memory_manager() -> MemoryManager:
    """Get the global memory manager."""
    return memory_manager