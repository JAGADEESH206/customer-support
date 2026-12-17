"""Troubleshooting agent - handles technical problem-solving."""

from typing import Dict, Any, Optional

from app.services.llm_service import get_llm_service
from app.memory.memory_manager import get_memory_manager
from app.agents.prompt_templates import TROUBLESHOOTING_AGENT_PROMPT
from app.utils.logger import get_logger

logger = get_logger(__name__)


class TroubleshootingAgent:
    """Specialized agent for technical troubleshooting."""

    def __init__(self):
        self.llm_service = get_llm_service()
        self.memory_manager = get_memory_manager()

    async def troubleshoot(
        self,
        issue: str,
        customer_id: Optional[str] = None,
        memory_context: Optional[str] = None,
    ) -> str:
        """Troubleshoot a technical issue."""
        prompt = TROUBLESHOOTING_AGENT_PROMPT.format(
            memory_context=memory_context or "No prior history for this customer.",
            issue=issue,
        )

        response = await self.llm_service.generate_with_system_prompt(
            system_prompt=prompt,
            user_message=issue,
            temperature=0.5,  # More deterministic for troubleshooting
        )

        return response

    async def handle_connection_issue(
        self,
        error_message: str,
        customer_id: str,
    ) -> Dict[str, Any]:
        """Handle connection-related issues."""
        context = await self.memory_manager.recall_customer_history(customer_id)

        # Check if similar connection issues were resolved before
        similar_memory = None
        for memory in context:
            if "connection" in memory.get("key", "").lower():
                similar_memory = memory
                break

        if similar_memory:
            return {
                "action": "reference_past_solution",
                "memory_key": similar_memory.get("key"),
                "response": similar_memory.get("value", {}).get("solution", ""),
            }

        return {
            "action": "troubleshoot_fresh",
            "response": await self.troubleshoot(error_message, customer_id),
        }

    async def handle_installation_issue(
        self,
        install_log: str,
        customer_id: str,
    ) -> Dict[str, Any]:
        """Handle installation-related issues."""
        history = await self.memory_manager.recall_customer_history(customer_id)

        # Look for previous installation struggles
        for memory in history:
            metadata = memory.get("metadata", {})
            if metadata.get("type") == "problem_solution":
                if "install" in metadata.get("problem_type", "").lower():
                    solution = memory.get("value", {}).get("solution", "")
                    if solution:
                        return {
                            "action": "reference_past_solution",
                            "solution": solution,
                            "success": metadata.get("success", False),
                        }

        return {
            "action": "fresh_troubleshoot",
            "response": await self.troubleshoot(
                f"Installation issue: {install_log}",
                customer_id,
            ),
        }


# Singleton instance
_troubleshooting_agent: Optional[TroubleshootingAgent] = None


def get_troubleshooting_agent() -> TroubleshootingAgent:
    """Get or create the troubleshooting agent instance."""
    global _troubleshooting_agent
    if _troubleshooting_agent is None:
        _troubleshooting_agent = TroubleshootingAgent()
    return _troubleshooting_agent