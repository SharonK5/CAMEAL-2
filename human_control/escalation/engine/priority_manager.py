"""
CAMEAL Escalation Priority Manager

Determines operational priority for escalated events.

Responsibilities:
- Calculate response priority
- Assign response SLA
- Recommend routing urgency

Does NOT:
- Decide whether to escalate
- Execute workflows
- Assign reviewers
"""

from dataclasses import dataclass
from typing import Dict, Optional


@dataclass(frozen=True)
class PriorityDecision:
    level: str
    rank: int
    response_time: str
    queue: str
    justification: str


class PriorityManager:
    """
    Calculates operational priority from escalation context.
    """

    PRIORITIES = {
        "P1": {
            "rank": 1,
            "response_time": "1 hour",
            "queue": "critical"
        },
        "P2": {
            "rank": 2,
            "response_time": "24 hours",
            "queue": "high"
        },
        "P3": {
            "rank": 3,
            "response_time": "72 hours",
            "queue": "standard"
        },
        "P4": {
            "rank": 4,
            "response_time": "7 days",
            "queue": "low"
        }
    }

    DOMAIN_PRIORITY = {
        "health": 1,
        "security": 1,
        "governance": 2,
        "climate": 2,
        "finance": 2,
        "agriculture": 3,
        "research": 4
    }

    def calculate(
        self,
        *,
        severity: str,
        domain: str,
        risk_score: float = 0.0,
        confidence: float = 1.0,
        security_event: bool = False,
        policy_violation: bool = False
    ) -> PriorityDecision:

        if security_event:
            return self._decision(
                "P1",
                "Active security event."
            )

        if policy_violation and severity == "critical":
            return self._decision(
                "P1",
                "Critical governance violation."
            )

        if severity == "critical":

            if domain in {"health", "security"}:
                return self._decision(
                    "P1",
                    "Life, safety, or security impact."
                )

            return self._decision(
                "P2",
                "Critical issue requiring expedited review."
            )

        if severity == "high":

            if risk_score >= 0.80:
                return self._decision(
                    "P2",
                    "High risk requires prompt review."
                )

            return self._decision(
                "P3",
                "High severity with moderate urgency."
            )

        if severity == "warning":

            if confidence < 0.70:
                return self._decision(
                    "P3",
                    "Low confidence requires analyst review."
                )

            return self._decision(
                "P4",
                "Routine monitoring."
            )

        return self._decision(
            "P4",
            "Informational event."
        )

    def _decision(
        self,
        level: str,
        justification: str
    ) -> PriorityDecision:

        config = self.PRIORITIES[level]

        return PriorityDecision(
            level=level,
            rank=config["rank"],
            response_time=config["response_time"],
            queue=config["queue"],
            justification=justification
        )
