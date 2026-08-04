"""
CAMEAL Assignment Engine

Coordinates assignment of escalation tasks to human reviewers.

Responsibilities:
- Resolve required reviewer roles
- Match qualified candidates
- Balance reviewer workload
- Produce auditable assignment decisions

Does NOT:
- Determine escalation
- Approve reviews
- Maintain reviewer registry
"""

from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from typing import List, Optional
from uuid import uuid4


class AssignmentStatus(Enum):
    PENDING = "pending"
    ASSIGNED = "assigned"
    FAILED = "failed"


@dataclass
class AssignmentResult:
    assignment_id: str = field(
        default_factory=lambda: f"ASN-{uuid4().hex[:8]}"
    )

    escalation_id: str = ""

    reviewer_id: Optional[str] = None

    reviewer_role: Optional[str] = None

    status: AssignmentStatus = AssignmentStatus.PENDING

    reason: Optional[str] = None

    candidate_count: int = 0

    assigned_at: datetime = field(
        default_factory=lambda:
        datetime.now(timezone.utc)
    )


class AssignmentEngine:
    """
    Coordinates reviewer assignment.
    """

    def __init__(
        self,
        role_mapper,
        expertise_matcher,
        workload_balancer
    ):
        self.role_mapper = role_mapper
        self.expertise_matcher = expertise_matcher
        self.workload_balancer = workload_balancer

    def assign(self, escalation: dict) -> AssignmentResult:
        """
        Determine the best reviewer for an escalation.
        """

        required_role = self.role_mapper.resolve_role(
            escalation
        )

        candidates = (
            self.expertise_matcher.find_candidates(
                escalation=escalation,
                required_role=required_role
            )
        )

        if not candidates:

            return AssignmentResult(
                escalation_id=escalation["id"],
                reviewer_role=required_role,
                status=AssignmentStatus.FAILED,
                candidate_count=0,
                reason="No qualified reviewers found."
            )

        reviewer = (
            self.workload_balancer.select_best(
                candidates
            )
        )

        if reviewer is None:

            return AssignmentResult(
                escalation_id=escalation["id"],
                reviewer_role=required_role,
                status=AssignmentStatus.FAILED,
                candidate_count=len(candidates),
                reason="No available reviewer."
            )

        return AssignmentResult(
            escalation_id=escalation["id"],
            reviewer_id=reviewer["id"],
            reviewer_role=required_role,
            status=AssignmentStatus.ASSIGNED,
            candidate_count=len(candidates),
            reason="Assigned using expertise and workload."
        )
