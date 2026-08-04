"""
CAMEAL Dead Letter Queue

Handles failed escalation events that cannot proceed
through normal human-control workflows.

Responsibilities:
- Capture failed escalation tasks
- Preserve failure context
- Support retries
- Enable recovery workflows
- Maintain auditability

Does NOT:
- Decide escalation severity
- Modify evidence
- Resolve failures automatically
"""

from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from typing import Dict, List, Optional
from uuid import uuid4


class DLQStatus(Enum):
    """
    Lifecycle state of failed escalation items.
    """

    QUARANTINED = "quarantined"

    INVESTIGATING = "investigating"

    RETRYING = "retrying"

    RECOVERED = "recovered"

    PERMANENT_FAILURE = "permanent_failure"



class FailureType(Enum):
    """
    Classification of escalation failures.
    """

    INVALID_PAYLOAD = "invalid_payload"

    ASSIGNMENT_FAILURE = "assignment_failure"

    WORKFLOW_FAILURE = "workflow_failure"

    TIMEOUT = "timeout"

    AUTHORITY_FAILURE = "authority_failure"

    INTEGRATION_FAILURE = "integration_failure"

    UNKNOWN = "unknown"



@dataclass
class DeadLetterItem:
    """
    Represents an escalation event
    that failed processing.
    """

    escalation_id: str

    failure_type: FailureType

    failure_reason: str

    original_payload: dict

    source_component: str

    status: DLQStatus = (
        DLQStatus.QUARANTINED
    )

    retry_count: int = 0

    max_retries: int = 3

    created_at: datetime = field(
        default_factory=lambda:
        datetime.now(timezone.utc)
    )

    updated_at: Optional[datetime] = None

    resolved_by: Optional[str] = None

    resolution_notes: Optional[str] = None

    dlq_id: str = field(
        default_factory=lambda:
        f"DLQ-{uuid4().hex[:8]}"
    )


class DeadLetterQueue:
    """
    Manages failed escalation events.
    """

    def __init__(self):

        self.items: Dict[str, DeadLetterItem] = {}


    def add(
        self,
        item: DeadLetterItem
    ) -> str:
        """
        Store failed escalation event.
        """

        self.items[item.dlq_id] = item

        return item.dlq_id


    def get_pending(
        self
    ) -> List[DeadLetterItem]:
        """
        Return unresolved failures.
        """

        return [
            item
            for item in self.items.values()
            if item.status in [
                DLQStatus.QUARANTINED,
                DLQStatus.INVESTIGATING,
                DLQStatus.RETRYING
            ]
        ]


    def mark_investigating(
        self,
        dlq_id: str
    ) -> bool:

        item = self.items.get(dlq_id)

        if not item:
            return False

        item.status = (
            DLQStatus.INVESTIGATING
        )

        item.updated_at = datetime.now(
            timezone.utc
        )

        return True


    def retry(
        self,
        dlq_id: str
    ) -> bool:
        """
        Attempt workflow retry.
        """

        item = self.items.get(dlq_id)

        if not item:
            return False


        if item.retry_count >= item.max_retries:

            item.status = (
                DLQStatus.PERMANENT_FAILURE
            )

            return False


        item.retry_count += 1

        item.status = (
            DLQStatus.RETRYING
        )

        item.updated_at = datetime.now(
            timezone.utc
        )

        return True


    def recover(
        self,
        dlq_id: str,
        reviewer: str,
        notes: str
    ) -> bool:
        """
        Mark failed item as recovered.
        """

        item = self.items.get(dlq_id)

        if not item:
            return False


        item.status = (
            DLQStatus.RECOVERED
        )

        item.resolved_by = reviewer

        item.resolution_notes = notes

        item.updated_at = datetime.now(
            timezone.utc
        )

        return True


    def get_failures_by_type(
        self,
        failure_type: FailureType
    ) -> List[DeadLetterItem]:

        return [
            item
            for item in self.items.values()
            if item.failure_type == failure_type
        ]
