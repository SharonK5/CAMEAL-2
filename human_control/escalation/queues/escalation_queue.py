"""
CAMEAL Escalation Queue

Primary intake queue for human intervention events.

Responsibilities:
- Receive escalation events
- Maintain queue state
- Prevent duplicates
- Track lifecycle

Does NOT:
- Evaluate escalation rules
- Assign reviewers
- Resolve cases
"""

from dataclasses import dataclass, asdict
from datetime import datetime, timezone
from typing import Dict, List, Optional
import uuid


@dataclass
class EscalationItem:

    escalation_id: str

    source: str

    domain: str

    severity: str

    reason: str

    evidence_reference: List[str]

    status: str

    created_at: str

    priority: Optional[int] = None



class EscalationQueue:


    def __init__(self):

        self.queue = []



    # ============================================================
    # Add escalation
    # ============================================================

    def enqueue(
        self,
        escalation: Dict
    ) -> EscalationItem:


        if self.exists(
            escalation.get("escalation_id")
        ):

            raise ValueError(
                "Duplicate escalation detected"
            )


        item = EscalationItem(

            escalation_id=
                escalation.get(
                    "escalation_id",
                    self._generate_id()
                ),

            source=
                escalation.get(
                    "source",
                    "unknown"
                ),

            domain=
                escalation.get(
                    "domain",
                    "unknown"
                ),

            severity=
                escalation.get(
                    "severity",
                    "warning"
                ),

            reason=
                escalation.get(
                    "reason",
                    ""
                ),

            evidence_reference=
                escalation.get(
                    "evidence_reference",
                    []
                ),

            status="pending",

            created_at=
                datetime.now(
                    timezone.utc
                ).isoformat(),

            priority=
                escalation.get(
                    "priority"
                )
        )


        self.queue.append(item)

        return item



    # ============================================================
    # Retrieve next item
    # ============================================================

    def dequeue(self):


        if not self.queue:

            return None


        item = self.queue.pop(0)

        item.status = "processing"


        return item



    # ============================================================
    # Peek queue
    # ============================================================

    def peek(self):

        if not self.queue:

            return None


        return self.queue[0]



    # ============================================================
    # Update status
    # ============================================================

    def update_status(
        self,
        escalation_id: str,
        status: str
    ):


        item = self.get(
            escalation_id
        )


        if not item:

            raise ValueError(
                "Escalation not found"
            )


        item.status = status


        return item



    # ============================================================
    # Retrieve item
    # ============================================================

    def get(
        self,
        escalation_id: str
    ):


        for item in self.queue:

            if item.escalation_id == escalation_id:

                return item


        return None



    # ============================================================
    # Duplicate check
    # ============================================================

    def exists(
        self,
        escalation_id: str
    ):


        if not escalation_id:

            return False


        return any(

            item.escalation_id == escalation_id

            for item in self.queue

        )



    # ============================================================
    # Queue statistics
    # ============================================================

    def size(self):

        return len(
            self.queue
        )



    def all_items(self):

        return [

            asdict(item)

            for item in self.queue

        ]



    # ============================================================
    # Utilities
    # ============================================================

    def _generate_id(self):

        return (
            "ESC-"
            +
            uuid.uuid4()
            .hex[:8]
        )
