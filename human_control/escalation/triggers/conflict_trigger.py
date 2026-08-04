"""
CAMEAL Conflict Escalation Trigger

Detects unresolved conflicts in:
- Evidence objects
- Context dimensions
- Knowledge relationships
- AI outputs
- Policy rules

The trigger detects and reports conflicts.
It does not resolve them.
"""

from typing import Dict, Any, List

from .base_trigger import BaseTrigger


class ConflictTrigger(BaseTrigger):
    """
    Escalates unresolved contradictions requiring
    human review or adjudication.
    """

    name = "conflict"

    def __init__(
        self,
        conflict_threshold: float = 0.70
    ):
        self.conflict_threshold = conflict_threshold


    def evaluate(
        self,
        event: Dict[str, Any]
    ) -> Dict[str, Any]:

        conflicts = event.get(
            "conflicts",
            []
        )

        if not conflicts:
            return self._no_trigger()


        conflict_score = self._calculate_conflict_score(
            conflicts
        )


        if conflict_score >= self.conflict_threshold:

            return self._trigger(
                conflict_score,
                conflicts,
                event
            )


        return self._no_trigger()


    def _calculate_conflict_score(
        self,
        conflicts: List[Dict[str, Any]]
    ) -> float:
        """
        Calculates overall conflict severity.

        Conflict resolution is intentionally excluded.
        """

        scores = []

        for conflict in conflicts:

            score = conflict.get(
                "severity",
                0.0
            )

            scores.append(score)


        if not scores:
            return 0.0


        return sum(scores) / len(scores)


    def _trigger(
        self,
        score: float,
        conflicts: List[Dict[str, Any]],
        event: Dict[str, Any]
    ) -> Dict[str, Any]:

        return {

            "triggered": True,

            "trigger_type": self.name,

            "severity": self._severity(score),

            "reason":
                "Unresolved conflict detected",

            "conflict_score": score,

            "conflicts": conflicts,

            "context": event.get(
                "context",
                {}
            ),

            "requires_human_review": True
        }


    def _no_trigger(self):

        return {

            "triggered": False,

            "trigger_type": self.name,

            "reason":
                "No significant conflict detected"

        }


    def _severity(
        self,
        score: float
    ) -> str:

        if score >= 0.90:
            return "critical"

        if score >= 0.75:
            return "high"

        if score >= 0.70:
            return "warning"

        return "informational"
