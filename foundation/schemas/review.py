"""
CAMEAL Review Schema

Canonical review object shared across CAMEAL.

Used by:
- Review Queue
- Assignment Engine
- HITL
- HOTL
- Governance
- Audit
- Learning
"""

from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from typing import Any, Dict, List, Optional
from uuid import uuid4


class ReviewStatus(Enum):
    PENDING = "pending"
    ASSIGNED = "assigned"
    IN_REVIEW = "in_review"
    WAITING_INFORMATION = "waiting_information"
    APPROVED = "approved"
    REJECTED = "rejected"
    MODIFIED = "modified"
    CANCELLED = "cancelled"
    CLOSED = "closed"


class ReviewDecision(Enum):
    NONE = "none"
    APPROVE = "approve"
    REJECT = "reject"
    MODIFY = "modify"
    ESCALATE = "escalate"
    REQUEST_INFORMATION = "request_information"


@dataclass
class Review:

    review_id: str = field(
        default_factory=lambda: f"REV-{uuid4().hex[:12]}"
    )

    escalation_id: str = ""

    assignment_id: Optional[str] = None

    reviewer_id: Optional[str] = None

    reviewer_role: Optional[str] = None

    domain: str = ""

    issue_type: str = ""

    status: ReviewStatus = ReviewStatus.PENDING

    decision: ReviewDecision = ReviewDecision.NONE

    priority: Optional[str] = None

    comments: Optional[str] = None

    recommendations: List[str] = field(
        default_factory=list
    )

    evidence_ids: List[str] = field(
        default_factory=list
    )

    context: Dict[str, Any] = field(
        default_factory=dict
    )

    metadata: Dict[str, Any] = field(
        default_factory=dict
    )

    created_at: datetime = field(
        default_factory=lambda:
        datetime.now(timezone.utc)
    )

    assigned_at: Optional[datetime] = None

    started_at: Optional[datetime] = None

    completed_at: Optional[datetime] = None

    updated_at: Optional[datetime] = None

    def validate(self) -> None:
        """
        Validate review invariants.
        """

        if not self.escalation_id:
            raise ValueError(
                "escalation_id is required."
            )

        if self.status != ReviewStatus.PENDING:
            if not self.reviewer_id:
                raise ValueError(
                    "reviewer_id is required after assignment."
                )

        if self.status in (
            ReviewStatus.APPROVED,
            ReviewStatus.REJECTED,
            ReviewStatus.MODIFIED,
            ReviewStatus.CLOSED,
        ):
            if self.decision == ReviewDecision.NONE:
                raise ValueError(
                    "Completed reviews require a decision."
                )

    def assign(
        self,
        reviewer_id: str,
        reviewer_role: str,
    ) -> None:

        self.reviewer_id = reviewer_id
        self.reviewer_role = reviewer_role
        self.status = ReviewStatus.ASSIGNED
        self.assigned_at = datetime.now(
            timezone.utc
        )
        self.updated_at = self.assigned_at

    def start(self) -> None:

        self.status = ReviewStatus.IN_REVIEW
        self.started_at = datetime.now(
            timezone.utc
        )
        self.updated_at = self.started_at

    def complete(
        self,
        decision: ReviewDecision,
        comments: Optional[str] = None,
    ) -> None:

        self.decision = decision
        self.comments = comments

        if decision == ReviewDecision.APPROVE:
            self.status = ReviewStatus.APPROVED

        elif decision == ReviewDecision.REJECT:
            self.status = ReviewStatus.REJECTED

        elif decision == ReviewDecision.MODIFY:
            self.status = ReviewStatus.MODIFIED

        elif decision == ReviewDecision.REQUEST_INFORMATION:
            self.status = (
                ReviewStatus.WAITING_INFORMATION
            )

        else:
            self.status = ReviewStatus.CLOSED

        self.completed_at = datetime.now(
            timezone.utc
        )

        self.updated_at = self.completed_at

    def add_recommendation(
        self,
        recommendation: str
    ) -> None:

        self.recommendations.append(
            recommendation
        )

    def add_evidence(
        self,
        evidence_id: str
    ) -> None:

        if evidence_id not in self.evidence_ids:
            self.evidence_ids.append(
                evidence_id
            )

    def to_dict(self) -> Dict[str, Any]:

        return {
            "review_id": self.review_id,
            "escalation_id": self.escalation_id,
            "assignment_id": self.assignment_id,
            "reviewer_id": self.reviewer_id,
            "reviewer_role": self.reviewer_role,
            "domain": self.domain,
            "issue_type": self.issue_type,
            "status": self.status.value,
            "decision": self.decision.value,
            "priority": self.priority,
            "comments": self.comments,
            "recommendations": self.recommendations,
            "evidence_ids": self.evidence_ids,
            "context": self.context,
            "metadata": self.metadata,
            "created_at": self.created_at.isoformat(),
            "assigned_at": (
                self.assigned_at.isoformat()
                if self.assigned_at else None
            ),
            "started_at": (
                self.started_at.isoformat()
                if self.started_at else None
            ),
            "completed_at": (
                self.completed_at.isoformat()
                if self.completed_at else None
            ),
            "updated_at": (
                self.updated_at.isoformat()
                if self.updated_at else None
            ),
        }
