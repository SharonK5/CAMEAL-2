"""
CAMEAL Drift Escalation Trigger

Detects when system drift exceeds governance thresholds.

Responsibilities:
    - Evaluate drift metrics
    - Compare against escalation thresholds
    - Generate escalation events

Does NOT:
    - Calculate drift
    - Retrain models
    - Modify models
    - Assign reviewers
"""

from dataclasses import dataclass
from typing import Dict, Any, Optional

from .base_trigger import BaseTrigger


@dataclass
class DriftEscalationEvent:
    triggered: bool
    severity: str
    trigger: str
    reason: str
    metadata: Dict[str, Any]


class DriftTrigger(BaseTrigger):
    """
    Evaluates model, data, and context drift signals.
    """

    name = "drift"

    DEFAULT_THRESHOLDS = {
        "warning": 0.15,
        "critical": 0.30
    }

    def __init__(
        self,
        thresholds: Optional[Dict[str, float]] = None
    ):
        self.thresholds = (
            thresholds
            if thresholds
            else self.DEFAULT_THRESHOLDS
        )


    def evaluate(
        self,
        event: Dict[str, Any]
    ) -> DriftEscalationEvent:

        drift_score = event.get(
            "drift_score"
        )

        drift_type = event.get(
            "drift_type",
            "unknown"
        )

        if drift_score is None:

            return DriftEscalationEvent(
                triggered=False,
                severity="none",
                trigger=self.name,
                reason="No drift score provided",
                metadata=event
            )


        if drift_score >= self.thresholds["critical"]:

            return DriftEscalationEvent(
                triggered=True,
                severity="critical",
                trigger=self.name,
                reason=(
                    f"Critical {drift_type} drift detected: "
                    f"{drift_score}"
                ),
                metadata=event
            )


        if drift_score >= self.thresholds["warning"]:

            return DriftEscalationEvent(
                triggered=True,
                severity="warning",
                trigger=self.name,
                reason=(
                    f"Warning {drift_type} drift detected: "
                    f"{drift_score}"
                ),
                metadata=event
            )


        return DriftEscalationEvent(
            triggered=False,
            severity="none",
            trigger=self.name,
            reason="Drift within acceptable limits",
            metadata=event
        )
