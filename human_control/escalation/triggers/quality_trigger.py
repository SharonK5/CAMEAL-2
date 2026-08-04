"""
CAMEAL Quality Escalation Trigger

Detects when quality assessment results require escalation
to human review.

This trigger does not calculate quality scores.
It evaluates the output of the Quality Engine.
"""

from dataclasses import dataclass, field
from typing import Any, Dict, List

from .base_trigger import BaseTrigger


@dataclass
class EscalationEvent:
    trigger: str
    triggered: bool
    severity: str
    reason: str
    evidence: Dict[str, Any] = field(default_factory=dict)
    metadata: Dict[str, Any] = field(default_factory=dict)


class QualityTrigger(BaseTrigger):

    name = "quality"

    def __init__(self, config: Dict[str, Any]):
        """
        Expected configuration:

        {
            "review_threshold": 0.75,
            "critical_threshold": 0.50
        }
        """
        self.review_threshold = config.get("review_threshold", 0.75)
        self.critical_threshold = config.get("critical_threshold", 0.50)

    def evaluate(self, quality_result: Dict[str, Any]) -> EscalationEvent:

        score = quality_result.get("quality_score", 0.0)

        if score <= self.critical_threshold:

            return EscalationEvent(
                trigger=self.name,
                triggered=True,
                severity="critical",
                reason="Quality score below critical threshold.",
                evidence=quality_result
            )

        if score < self.review_threshold:

            return EscalationEvent(
                trigger=self.name,
                triggered=True,
                severity="high",
                reason="Quality score requires human review.",
                evidence=quality_result
            )

        return EscalationEvent(
            trigger=self.name,
            triggered=False,
            severity="none",
            reason="Quality acceptable.",
            evidence=quality_result
        )
