"""
CAMEAL Confidence Escalation Trigger

Detects confidence-related escalation conditions.

Responsibilities:
- Evaluate confidence values.
- Detect threshold violations.
- Produce standardized escalation events.

Does NOT:
- Calculate confidence.
- Validate confidence.
- Assign reviewers.
- Execute workflows.
"""

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional


@dataclass
class EscalationEvent:
    trigger: str
    triggered: bool
    reason: str
    confidence: float
    evidence: List[str] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)
    timestamp: str = field(
        default_factory=lambda: datetime.now(timezone.utc).isoformat()
    )


class ConfidenceTrigger:
    """
    Detects confidence-based escalation events.
    """

    DEFAULT_THRESHOLD = 0.85

    @property
    def name(self) -> str:
        return "confidence"

    def __init__(self, threshold: Optional[float] = None):
        self.threshold = threshold or self.DEFAULT_THRESHOLD

    def evaluate(self, event: Dict[str, Any]) -> EscalationEvent:
        """
        Evaluate an event and determine whether confidence
        should trigger escalation.

        Expected event:

        {
            "confidence": 0.74,
            "source": "...",
            "context": {...}
        }
        """

        confidence = event.get("confidence")

        if confidence is None:
            return EscalationEvent(
                trigger=self.name,
                triggered=True,
                reason="Missing confidence score",
                confidence=0.0,
                evidence=["confidence_not_provided"],
                metadata=event,
            )

        if not isinstance(confidence, (int, float)):
            return EscalationEvent(
                trigger=self.name,
                triggered=True,
                reason="Invalid confidence value",
                confidence=0.0,
                evidence=["confidence_not_numeric"],
                metadata=event,
            )

        if confidence < self.threshold:
            return EscalationEvent(
                trigger=self.name,
                triggered=True,
                reason=(
                    f"Confidence {confidence:.2f} "
                    f"is below threshold {self.threshold:.2f}"
                ),
                confidence=confidence,
                evidence=["confidence_below_threshold"],
                metadata=event,
            )

        return EscalationEvent(
            trigger=self.name,
            triggered=False,
            reason="Confidence acceptable",
            confidence=confidence,
            evidence=[],
            metadata=event,
        )
