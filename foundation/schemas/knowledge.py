"""
CAMEAL Knowledge Schema

Represents validated knowledge synthesized from one or more
evidence objects.

A Knowledge object is:

- traceable
- explainable
- versioned
- contextual
- evidence-backed
"""

from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from typing import Any, Dict, List, Optional
from uuid import uuid4


class KnowledgeStatus(Enum):
    DRAFT = "draft"
    VALIDATED = "validated"
    APPROVED = "approved"
    ARCHIVED = "archived"


@dataclass
class Knowledge:

    id: str = field(
        default_factory=lambda:
        f"KNO-{uuid4().hex[:12]}"
    )

    title: str = ""

    domain: str = ""

    knowledge_type: str = ""

    statement: str = ""

    status: KnowledgeStatus = (
        KnowledgeStatus.DRAFT
    )

    confidence_score: Optional[float] = None

    quality_score: Optional[float] = None

    uncertainty_score: Optional[float] = None

    evidence_ids: List[str] = field(
        default_factory=list
    )

    context_id: Optional[str] = None

    provenance_id: Optional[str] = None

    ontology_terms: List[str] = field(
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

    version: int = 1

    def validate(self) -> None:

        if not self.title:
            raise ValueError(
                "Knowledge title is required."
            )

        if not self.statement:
            raise ValueError(
                "Knowledge statement is required."
            )

        if len(self.evidence_ids) == 0:
            raise ValueError(
                "Knowledge must reference evidence."
            )

        for score_name in (
            "confidence_score",
            "quality_score",
            "uncertainty_score",
        ):
            score = getattr(self, score_name)

            if score is not None:

                if not (0.0 <= score <= 1.0):

                    raise ValueError(
                        f"{score_name} must be between 0 and 1."
                    )

    def update_status(
        self,
        status: KnowledgeStatus
    ) -> None:

        self.status = status

        self.updated_at = datetime.now(
            timezone.utc
        )

    def add_evidence(
        self,
        evidence_id: str
    ) -> None:

        if evidence_id not in self.evidence_ids:
            self.evidence_ids.append(evidence_id)

    def to_dict(self):

        return {

            "id": self.id,

            "title": self.title,

            "domain": self.domain,

            "knowledge_type": self.knowledge_type,

            "statement": self.statement,

            "status": self.status.value,

            "confidence_score": self.confidence_score,

            "quality_score": self.quality_score,

            "uncertainty_score": self.uncertainty_score,

            "evidence_ids": self.evidence_ids,

            "context_id": self.context_id,

            "provenance_id": self.provenance_id,

            "ontology_terms": self.ontology_terms,

            "metadata": self.metadata,

            "version": self.version,

            "created_at": self.created_at.isoformat(),

            "updated_at":
                self.updated_at.isoformat()
                if self.updated_at
                else None
        }
