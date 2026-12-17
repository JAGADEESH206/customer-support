"""Support agent - the main AI agent handling customer interactions."""

from typing import Dict, Any, Optional, List

from app.services.llm_service import get_llm_service
from app.memory.memory_manager import get_memory_manager
from app.agents.prompt_templates import SUPPORT_AGENT_SYSTEM_PROMPT
from app.agents.troubleshooting_agent import TroubleshootingAgent
from app.agents.escalation_agent import EscalationAgent
from app.utils.logger import get_logger

logger = get_logger(__name__)


class SupportAgent:
    """Main support agent orchestrating memory-augmented responses."""

    def __init__(self):
        self.llm_service = get_llm_service()
        self.memory_manager = get_memory_manager()
        self.troubleshooting_agent = TroubleshootingAgent()
        self.escalation_agent = EscalationAgent()

    async def handle_message(
        self,
        customer_id: str,
        message: str,
        conversation_history: Optional[List[Dict[str, str]]] = None,
    ) -> Dict[str, Any]:
        """Handle an incoming customer message."""
        # 1. Recall relevant memories
        memory_context_data = await self.memory_manager.recall_for_chat(
            customer_id, message
        )
        memory_context = memory_context_data.get("context", "")

        # 2. Check for escalation signals
        escalation_check = await self.memory_manager.detect_escalation_signal(
            customer_id, message
        )

        # 3. Detect if this is a technical issue needing troubleshooting
        is_technical = self._is_technical_issue(message)

        # 4. Generate response using appropriate agent
        if is_technical:
            agent_response = await self.troubleshooting_agent.troubleshoot(
                issue=message,
                memory_context=memory_context,
            )
        else:
            agent_response = await self._generate_support_response(
                message, memory_context, conversation_history
            )

        # 5. If escalation signals detected, add note
        if escalation_check.get("should_escalate"):
            agent_response += (
                "\n\n[Internal note: This issue has recurred. "
                "Consider escalating to a human agent.]"
            )

        return {
            "response": agent_response,
            "memory_used": memory_context_data.get("has_memory", False),
            "is_technical": is_technical,
            "escalation_recommended": escalation_check.get("should_escalate", False),
            "escalation_signals": escalation_check.get("signals", []),
        }

    async def _generate_support_response(
        self,
        message: str,
        memory_context: str,
        conversation_history: Optional[List[Dict[str, str]]] = None,
    ) -> str:
        """Generate a standard support response."""
        system_prompt = SUPPORT_AGENT_SYSTEM_PROMPT.format(
            memory_context=memory_context or "No prior history for this customer."
        )

        messages = [{"role": "system", "content": system_prompt}]

        # Add conversation history
        if conversation_history:
            for msg in conversation_history[-6:]:
                messages.append({
                    "role": "user" if msg.get("sender") == "user" else "assistant",
                    "content": msg.get("content", ""),
                })

        messages.append({"role": "user", "content": message})

        return await self.llm_service.generate_response(messages)

    def _is_technical_issue(self, message: str) -> bool:
        """Simple heuristic to detect technical issues."""
        technical_keywords = [
            "error", "not working", "crash", "bug", "failed", "broken",
            "issue with", "problem with", "can't", "cannot", "won't",
            "timeout", "500", "404", "install", "setup", "configure",
        ]
        message_lower = message.lower()
        return any(kw in message_lower for kw in technical_keywords)


# Singleton instance
_support_agent: Optional[SupportAgent] = None


def get_support_agent() -> SupportAgent:
    """Get or create the support agent instance."""
    global _support_agent
    if _support_agent is None:
        _support_agent = SupportAgent()
    return _support_agent