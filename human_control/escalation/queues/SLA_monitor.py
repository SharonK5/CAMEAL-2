"""
CAMEAL SLA Monitor

Monitors human escalation response times
against governance-defined SLA thresholds.

Responsibilities:
- SLA tracking
- breach detection
- warning generation
- compliance metrics

Does NOT:
- assign reviewers
- modify escalation decisions
- close cases
"""

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Dict, Any


@dataclass
class SLAStatus:

    escalation_id: str
    severity: str
    elapsed_minutes: float
    target_minutes: int
    status: str
    breached: bool
    warning: bool



class SLAMonitor:


    DEFAULT_SLA = {

        "critical": 60,

        "high": 1440,

        "warning": 4320,

        "informational": 10080

    }


    def __init__(
        self,
        sla_config: Dict[str, int] = None
    ):

        self.sla_config = (
            sla_config
            if sla_config
            else self.DEFAULT_SLA
        )


    def check(
        self,
        escalation: Dict[str, Any]
    ) -> SLAStatus:


        created_at = datetime.fromisoformat(
            escalation["created_at"]
        )


        now = datetime.now(timezone.utc)


        elapsed = (
            now - created_at
        ).total_seconds() / 60


        severity = escalation.get(
            "severity",
            "warning"
        )


        target = self.sla_config.get(
            severity,
            self.sla_config["warning"]
        )


        percentage = elapsed / target


        breached = elapsed > target

        warning = (
            percentage >= 0.80
            and not breached
        )


        if breached:

            status = "breached"

        elif warning:

            status = "approaching"

        else:

            status = "within_sla"


        return SLAStatus(

            escalation_id=
                escalation["escalation_id"],

            severity=severity,

            elapsed_minutes=round(
                elapsed,
                2
            ),

            target_minutes=target,

            status=status,

            breached=breached,

            warning=warning
        )
