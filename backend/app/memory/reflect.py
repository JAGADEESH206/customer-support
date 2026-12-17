"""Memory reflection module - generates insights from stored memories."""

from typing import List, Dict, Any
from datetime import datetime
from collections import Counter

from app.utils.logger import get_logger

logger = get_logger(__name__)


class MemoryReflector:
    """Generates insights from customer memories."""

    def __init__(self, llm_service=None):
        self.llm_service = llm_service

    def analyze_problem_patterns(self, memories: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Analyze patterns in a customer's problems."""
        problem_types = []
        success_count = 0
        total_problems = 0

        for memory in memories:
            metadata = memory.get("metadata", {})
            if metadata.get("type") == "problem_solution":
                total_problems += 1
                problem_types.append(metadata.get("problem_type", "unknown"))
                if metadata.get("success"):
                    success_count += 1

        if not problem_types:
            return {"patterns": [], "success_rate": 0, "total_problems": 0}

        # Find most common problem types
        common_problems = Counter(problem_types).most_common(3)

        return {
            "patterns": [
                {"type": ptype, "count": count}
                for ptype, count in common_problems
            ],
            "success_rate": success_count / total_problems if total_problems > 0 else 0,
            "total_problems": total_problems,
        }

    def analyze_customer_journey(
        self, memories: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """Analyze the customer's journey over time."""
        events = []

        for memory in memories:
            metadata = memory.get("metadata", {})
            event_type = metadata.get("type", "unknown")
            timestamp = memory.get("value", {}).get("timestamp", None)

            events.append({
                "type": event_type,
                "timestamp": timestamp,
                "key": memory.get("key", ""),
            })

        # Sort by timestamp
        events.sort(key=lambda x: x["timestamp"] or "", reverse=True)

        return {
            "total_events": len(events),
            "recent_events": events[:10],
            "journey_length": len(events),
        }

    def identify_recurring_issues(
        self, memories: List[Dict[str, Any]]
    ) -> List[Dict[str, Any]]:
        """Identify issues that keep coming back."""
        issue_counts = Counter()

        for memory in memories:
            metadata = memory.get("metadata", {})
            if metadata.get("type") == "problem_solution" and not metadata.get("success"):
                issue_counts[metadata.get("problem_type", "unknown")] += 1

        return [
            {"issue": issue, "count": count}
            for issue, count in issue_counts.most_common(5)
            if count > 1
        ]

    async def generate_insight_summary(
        self,
        customer_id: str,
        memories: List[Dict[str, Any]],
    ) -> str:
        """Generate a human-readable summary of customer insights."""
        patterns = self.analyze_problem_patterns(memories)
        recurring = self.identify_recurring_issues(memories)

        summary_parts = []

        if patterns["total_problems"] > 0:
            summary_parts.append(
                f"Customer has {patterns['total_problems']} recorded problems "
                f"with a {patterns['success_rate']:.0%} resolution rate."
            )

        if patterns["patterns"]:
            top = patterns["patterns"][0]
            summary_parts.append(
                f"Most common issue: {top['type']} ({top['count']} occurrences)."
            )

        if recurring:
            summary_parts.append(
                f"Recurring unresolved issues detected: "
                f"{', '.join(r['issue'] for r in recurring[:3])}."
            )

        return " ".join(summary_parts) if summary_parts else "No significant history yet."


# Singleton instance
_reflector: Optional[MemoryReflector] = None


def get_reflector(llm_service=None) -> MemoryReflector:
    """Get or create the memory reflector instance."""
    global _reflector
    if _reflector is None:
        _reflector = MemoryReflector(llm_service)
    return _reflector