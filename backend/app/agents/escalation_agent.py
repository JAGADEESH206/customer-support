"""Escalation agent - transfers unresolved cases to human agents."""

from typing import Dict, Any, Optional

from app.memory.memory_manager import get_memory_manager
from app.agents.prompt_templates import ESCALATION_AGENT_PROMPT
from app.services.llm_service import get_llm_service
from app.utils.logger import get_logger

logger = get_logger(__name__)


class EscalationAgent:
    """Handles escalation of issues that need human intervention."""

    def __init__(self):
        self.memory_manager = get_memory_manager()
        self.llm_service = get_llm_service()

    async def should_escalate(
        self,
        customer_id: str,
        issue: str,
        conversation_history: list,
    ) -> Dict[str, Any]:
        """Determine if an issue should be escalated."""
        memory_context = await self.memory_manager.recall_customer_history(
            customer_id, limit=20
        )

        prompt = ESCALATION_AGENT_PROMPT.format(
            memory_context=str(memory_context)[:500],
            situation=f"Customer: {issue}\nHistory: {conversation_history[-3:]}\n"
                      f"Memories: {len(memory_context)} past interactions",
        )

        response = await self.llm_service.generate_with_system_prompt(
            system_prompt=prompt,
            user_message=issue,
            temperature=0.3,
        )

        # Parse the response for escalation decision
        should_escalate = "yes" in response.lower() and "escalate: yes" in response.lower()

        return {
            "should_escalate": should_escalate,
            "ai_assessment": response,
            "customer_id": customer_id,
            "reason": "AI-generated assessment indicates need for human review",
        }

    async def create_escalation_ticket(
        self,
        customer_id: str,
        issue: str,
        conversation_history: list,
        reason: str,
    ) -> Dict[str, Any]:
        """Create an escalation ticket for a human agent."""
        memory_context = await self.memory_manager.recall_customer_history(
            customer_id, limit=30
        )

        ticket_data = {
            "customer_id": customer_id,
            "issue": issue,
            "reason": reason,
            "conversation_history": conversation_history[-10:] if conversation_history else [],
            "customer_memories": memory_context[:5] if memory_context else [],
            "priority": "high",  # Escalated issues default to high priority
            "tags": ["escalated", "ai-agent", "memory-augmented"],
        }

        logger.info(f"Escalating issue for customer {customer_id}: {issue}")

        return {
            "status": "created",
            "ticket_data": ticket_data,
            "message": "Issue escalated to human support team",
        }

    async def handle(
        self,
        customer_id: str,
        issue: str,
        conversation_history: list,
    ) -> Dict[str, Any]:
        """Main escalation handler."""
        assessment = await self.should_escalate(customer_id, issue, conversation_history)

        if assessment["should_escalate"]:
            return await self.create_escalation_ticket(
                customer_id,
                issue,
                conversation_history,
                assessment["ai_assessment"],
            )

        return {
            "should_escalate": False,
            "message": "Issue can be handled by AI agent",
        }