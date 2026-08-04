"""
CAMEAL Escalation History Manager

Maintains immutable lifecycle records of
human escalation events.

Responsibilities:
- Record escalation lifecycle
- Track decisions
- Maintain audit lineage
- Provide historical queries
- Generate learning signals

Does NOT:
- decide escalation
- assign reviewers
- modify decisions
"""

from dataclasses import dataclass, asdict
from datetime import datetime, timezone
from typing import Dict, List, Optional
import uuid


@dataclass
class EscalationRecord:

    escalation_id: str

    event_type: str

    domain: str

    severity: str

    trigger_source: str

    reason: str

    evidence_reference: List[str]

    status: str

    created_at: str

    assigned_to: Optional[str] = None

    decision: Optional[str] = None

    justification: Optional[str] = None

    resolved_at: Optional[str] = None

    learning_signal: Optional[Dict] = None



class EscalationHistory:


    def __init__(self):

        self.records = []


    # ------------------------------------------------------------
    # Create history record
    # ------------------------------------------------------------

    def create_record(
        self,
        event: Dict
    ) -> EscalationRecord:


        record = EscalationRecord(

            escalation_id=
                event.get(
                    "escalation_id",
                    f"ESC-{uuid.uuid4().hex[:8]}"
                ),

            event_type=
                event.get(
                    "event_type",
                    "unknown"
                ),

            domain=
                event.get(
                    "domain",
                    "unknown"
                ),

            severity=
                event.get(
                    "severity",
                    "warning"
                ),

            trigger_source=
                event.get(
                    "trigger_source",
                    "system"
                ),

            reason=
                event.get(
                    "reason",
                    ""
                ),

            evidence_reference=
                event.get(
                    "evidence_reference",
                    []
                ),

            status="created",

            created_at=
                datetime.now(
                    timezone.utc
                ).isoformat()

        )


        self.records.append(record)

        return record



    # ------------------------------------------------------------
    # Update escalation lifecycle
    # ------------------------------------------------------------

    def update_record(
        self,
        escalation_id: str,
        updates: Dict
    ):


        record = self.get_record(
            escalation_id
        )


        if not record:

            raise ValueError(
                "Escalation record not found"
            )


        for key, value in updates.items():

            if hasattr(
                record,
                key
            ):

                setattr(
                    record,
                    key,
                    value
                )


        return record



    # ------------------------------------------------------------
    # Retrieve record
    # ------------------------------------------------------------

    def get_record(
        self,
        escalation_id: str
    ):


        for record in self.records:

            if (
                record.escalation_id
                ==
                escalation_id
            ):

                return record


        return None



    # ------------------------------------------------------------
    # Search history
    # ------------------------------------------------------------

    def search(
        self,
        domain=None,
        severity=None,
        status=None
    ):


        results = self.records


        if domain:

            results = [

                r for r in results

                if r.domain == domain

            ]


        if severity:

            results = [

                r for r in results

                if r.severity == severity

            ]


        if status:

            results = [

                r for r in results

                if r.status == status

            ]


        return results



    # ------------------------------------------------------------
    # Export audit history
    # ------------------------------------------------------------

    def export(self):

        return [

            asdict(record)

            for record

            in self.records

        ]
