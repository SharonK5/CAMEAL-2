"""
CAMEAL Escalation Schema

Canonical escalation object shared across CAMEAL.

Used by:
- Intelligence Layer
- Escalation Engine
- Queue Manager
- Assignment Engine
- Human Review
- Governance
- Reporting
"""

from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from typing import Any, Dict, List, Optional
from uuid import uuid4


class EscalationSeverity(Enum):
    INFORMATIONAL = "informational"
    WARNING = "warning"
    HIGH = "high"
    CRITICAL = "critical"


class EscalationStatus(Enum):
    CREATED = "created"
    QUEUED = "queued"
    ASSIGNED = "assigned"
    IN_REVIEW = "in_review"
    RESOLVED = "resolved"
    CLOSED = "closed"
    FAILED = "failed"


@dataclass
class Escalation:

    id: str = field(
        default_factory=lambda: f"ESC-{uuid4().hex[:12]}"
    )

    source_component: str = ""

    domain: str = ""

    issue_type: str = ""

    severity: EscalationSeverity = (
        EscalationSeverity.WARNING
    )

    status: EscalationStatus = (
        EscalationStatus.CREATED
    )

    confidence_score: Optional[float] = None

    quality_score: Optional[float] = None

    risk_score: Optional[float] = None

    context: Dict[str, Any] = field(
        default_factory=dict
    )

    evidence_ids: List[str] = field(
        default_factory=list
    )

    metadata: Dict[str, Any] = field(
        default_factory=dict
    )

    created_at: datetime = field(
        default_factory=lambda:
        datetime.now(timezone.utc)
    )

    updated_at: Optional[datetime] = None

    def validate(self) -> None:
        """
        Validate required invariants.
        Raises ValueError on invalid state.
        """

        if not self.source_component:
            raise ValueError(
                "source_component is required."
            )

        if not self.domain:
            raise ValueError(
                "domain is required."
            )

        if self.severity == EscalationSeverity.CRITICAL:
            if self.risk_score is None:
                raise ValueError(
                    "Critical escalations require a risk_score."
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

    def update_status(
        self,
        status: EscalationStatus
    ) -> None:
        """
        Update lifecycle status.
        """
        self.status = status
        self.updated_at = datetime.now(
            timezone.utc
        )

    def add_evidence(
        self,
        evidence_id: str
    ) -> None:
        """
        Attach supporting evidence.
        """
        if evidence_id not in self.evidence_ids:
            self.evidence_ids.append(evidence_id)

    def to_dict(self) -> Dict[str, Any]:
        """
        Serialize for storage or transport.
        """
        return {
            "id": self.id,
            "source_component": self.source_component,
            "domain": self.domain,
            "issue_type": self.issue_type,
            "severity": self.severity.value,
            "status": self.status.value,
            "confidence_score": self.confidence_score,
            "quality_score": self.quality_score,
            "risk_score": self.risk_score,
            "context": self.context,
            "evidence_ids": self.evidence_ids,
            "metadata": self.metadata,
            "created_at": self.created_at.isoformat(),
            "updated_at": (
                self.updated_at.isoformat()
                if self.updated_at
                else None
            ),
        }
