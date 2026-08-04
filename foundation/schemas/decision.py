"""
CAMEAL Decision Schema

Canonical decision object representing the outcome of
human or automated decision processes.

Used by:
- Human Review
- Decision Intelligence
- Accountability
- Learning
- Governance
- Reporting
"""

from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from typing import Any, Dict, List, Optional
from uuid import uuid4


class DecisionType(Enum):
    AUTOMATED = "automated"
    HUMAN = "human"
    HYBRID = "hybrid"


class DecisionOutcome(Enum):
    APPROVED = "approved"
    APPROVED_WITH_MODIFICATIONS = "approved_with_modifications"
    REJECTED = "rejected"
    DEFERRED = "deferred"
    ESCALATED = "escalated"
    INFORMATION_REQUESTED = "information_requested"


class DecisionStatus(Enum):
    DRAFT = "draft"
    FINAL = "final"
    SUPERSEDED = "superseded"
    ARCHIVED = "archived"


@dataclass
class Decision:

    id: str = field(
        default_factory=lambda: f"DEC-{uuid4().hex[:12]}"
    )

    escalation_id: Optional[str] = None

    review_id: Optional[str] = None

    assignment_id: Optional[str] = None

    decision_type: DecisionType = DecisionType.HUMAN

    outcome: DecisionOutcome = DecisionOutcome.DEFERRED

    status: DecisionStatus = DecisionStatus.DRAFT

    domain: str = ""

    rationale: str = ""

    decided_by: Optional[str] = None

    approved_by: Optional[str] = None

    confidence_score: Optional[float] = None

    quality_score: Optional[float] = None

    risk_score: Optional[float] = None

    evidence_ids: List[str] = field(
        default_factory=list
    )

    recommendations: List[str] = field(
        default_factory=list
    )

    conditions: List[str] = field(
        default_factory=list
    )

    metadata: Dict[str, Any] = field(
        default_factory=dict
    )

    created_at: datetime = field(
        default_factory=lambda:
        datetime.now(timezone.utc)
    )

    finalized_at: Optional[datetime] = None


    def validate(self) -> None:
        """
        Validate decision integrity.
        """

        if not self.domain:
            raise ValueError(
                "domain is required."
            )

        if not self.rationale.strip():
            raise ValueError(
                "Decision rationale is required."
            )

        if self.status == DecisionStatus.FINAL:

            if not self.decided_by:
                raise ValueError(
                    "Final decisions require decided_by."
                )

            if self.finalized_at is None:
                raise ValueError(
                    "Final decisions require finalized_at."
                )

        for score_name in (
            "confidence_score",
            "quality_score",
            "risk_score",
        ):
            score = getattr(self, score_name)
            if score is not None and not (0.0 <= score <= 1.0):
                raise ValueError(
                    f"{score_name} must be between 0.0 and 1.0."
                )


    def finalize(
        self,
        actor_id: str
    ) -> None:
        """
        Finalize decision.
        """

        self.decided_by = actor_id

        self.status = DecisionStatus.FINAL

        self.finalized_at = datetime.now(
            timezone.utc
        )

        self.validate()


    def add_recommendation(
        self,
        recommendation: str
    ) -> None:

        self.recommendations.append(
            recommendation
        )


    def add_condition(
        self,
        condition: str
    ) -> None:

        self.conditions.append(
            condition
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

            "id": self.id,

            "escalation_id": self.escalation_id,

            "review_id": self.review_id,

            "assignment_id": self.assignment_id,

            "decision_type": self.decision_type.value,

            "outcome": self.outcome.value,

            "status": self.status.value,

            "domain": self.domain,

            "rationale": self.rationale,

            "decided_by": self.decided_by,

            "approved_by": self.approved_by,

            "confidence_score": self.confidence_score,

            "quality_score": self.quality_score,

            "risk_score": self.risk_score,

            "evidence_ids": self.evidence_ids,

            "recommendations": self.recommendations,

            "conditions": self.conditions,

            "metadata": self.metadata,

            "created_at": self.created_at.isoformat(),

            "finalized_at": (
                self.finalized_at.isoformat()
                if self.finalized_at
                else None
            )
        }
