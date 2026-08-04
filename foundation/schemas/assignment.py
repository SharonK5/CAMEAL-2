"""
CAMEAL Assignment Schema

Canonical assignment object shared across CAMEAL.

Used by:
- Assignment Engine
- Review Queue
- Governance
- Audit
- Reporting
"""

from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from typing import Any, Dict, List, Optional
from uuid import uuid4


class AssignmentStatus(Enum):
    PENDING = "pending"
    ASSIGNED = "assigned"
    ACCEPTED = "accepted"
    DECLINED = "declined"
    REASSIGNED = "reassigned"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


class AssignmentPriority(Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


@dataclass
class Assignment:

    id: str = field(
        default_factory=lambda: f"ASN-{uuid4().hex[:12]}"
    )

    escalation_id: str = ""

    reviewer_id: Optional[str] = None

    reviewer_role: Optional[str] = None

    assigned_by: str = "assignment_engine"

    priority: AssignmentPriority = (
        AssignmentPriority.MEDIUM
    )

    status: AssignmentStatus = (
        AssignmentStatus.PENDING
    )

    assignment_reason: Optional[str] = None

    expertise_score: Optional[float] = None

    workload_score: Optional[float] = None

    authority_level: Optional[str] = None

    jurisdiction: Optional[str] = None

    due_at: Optional[datetime] = None

    created_at: datetime = field(
        default_factory=lambda:
        datetime.now(timezone.utc)
    )

    updated_at: Optional[datetime] = None

    accepted_at: Optional[datetime] = None

    completed_at: Optional[datetime] = None

    metadata: Dict[str, Any] = field(
        default_factory=dict
    )

    tags: List[str] = field(
        default_factory=list
    )

    def validate(self) -> None:
        """
        Validate assignment integrity.
        """

        if not self.escalation_id:
            raise ValueError(
                "escalation_id is required."
            )

        if (
            self.status != AssignmentStatus.PENDING
            and not self.reviewer_id
        ):
            raise ValueError(
                "reviewer_id is required once assigned."
            )

        for score_name in (
            "expertise_score",
            "workload_score",
        ):
            score = getattr(self, score_name)
            if score is not None and not (0.0 <= score <= 1.0):
                raise ValueError(
                    f"{score_name} must be between 0.0 and 1.0."
                )

    def update_status(
        self,
        status: AssignmentStatus
    ) -> None:

        self.status = status
        self.updated_at = datetime.now(
            timezone.utc
        )

    def accept(self) -> None:

        self.status = AssignmentStatus.ACCEPTED
        self.accepted_at = datetime.now(
            timezone.utc
        )
        self.updated_at = self.accepted_at

    def complete(self) -> None:

        now = datetime.now(timezone.utc)

        self.status = AssignmentStatus.COMPLETED
        self.completed_at = now
        self.updated_at = now

    def to_dict(self) -> Dict[str, Any]:

        return {
            "id": self.id,
            "escalation_id": self.escalation_id,
            "reviewer_id": self.reviewer_id,
            "reviewer_role": self.reviewer_role,
            "assigned_by": self.assigned_by,
            "priority": self.priority.value,
            "status": self.status.value,
            "assignment_reason": self.assignment_reason,
            "expertise_score": self.expertise_score,
            "workload_score": self.workload_score,
            "authority_level": self.authority_level,
            "jurisdiction": self.jurisdiction,
            "due_at": (
                self.due_at.isoformat()
                if self.due_at else None
            ),
            "created_at": self.created_at.isoformat(),
            "updated_at": (
                self.updated_at.isoformat()
                if self.updated_at else None
            ),
            "accepted_at": (
                self.accepted_at.isoformat()
                if self.accepted_at else None
            ),
            "completed_at": (
                self.completed_at.isoformat()
                if self.completed_at else None
            ),
            "metadata": self.metadata,
            "tags": self.tags,
        }
