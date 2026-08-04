from dataclasses import dataclass, field
from typing import Any, Dict, Optional

from .base_trigger import BaseTrigger


@dataclass(slots=True)
class EscalationEvent:
    trigger: str
    severity: str
    priority: int
    reason: str
    metadata: Dict[str, Any] = field(default_factory=dict)


class RiskTrigger(BaseTrigger):
    """
    Detects when calculated risk exceeds escalation thresholds.

    This class does not calculate risk. It evaluates an existing
    risk assessment against configured escalation thresholds.
    """

    name = "risk"

    DEFAULT_THRESHOLDS = {
        "critical": 0.80,
        "high": 0.60,
        "moderate": 0.40
    }

    DEFAULT_PRIORITIES = {
        "critical": 4,
        "high": 3,
        "moderate": 2
    }

    def __init__(
        self,
        thresholds: Optional[Dict[str, float]] = None
    ):
        self.thresholds = thresholds or self.DEFAULT_THRESHOLDS

    def evaluate(
        self,
        assessment: Dict[str, Any]
    ) -> Optional[EscalationEvent]:

        score = assessment.get("risk_score")

        if score is None:
            return None

        severity = self._severity(score)

        if severity is None:
            return None

        return EscalationEvent(
            trigger=self.name,
            severity=severity,
            priority=self.DEFAULT_PRIORITIES[severity],
            reason=f"Risk score ({score:.2f}) exceeds {severity} threshold.",
            metadata={
                "assessment_id": assessment.get("assessment_id"),
                "risk_score": score,
                "domain": assessment.get("domain"),
                "hazard": assessment.get("hazard"),
                "location": assessment.get("location"),
                "confidence": assessment.get("confidence")
            }
        )

    def _severity(self, score: float) -> Optional[str]:

        if score >= self.thresholds["critical"]:
            return "critical"

        if score >= self.thresholds["high"]:
            return "high"

        if score >= self.thresholds["moderate"]:
            return "moderate"

        return None
