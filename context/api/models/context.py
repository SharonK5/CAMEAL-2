"""
Public Context API Model.

Represents the externally visible governed context contract.

This model contains:
- identity
- context state
- provenance references
- confidence information

It does not contain business logic.
"""

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any, Dict, Optional
from uuid import uuid4


@dataclass(frozen=True)
class GovernanceContext:
    """
    Immutable governance context object.

    A context represents a validated interpretation
    of evidence within a defined environment.
    """

    context_id: str

    dimensions: Dict[str, Any]

    metadata: Dict[str, Any] = field(
        default_factory=dict
    )

    evidence_refs: list[str] = field(
        default_factory=list
    )

    provenance: Dict[str, Any] = field(
        default_factory=dict
    )

    confidence: Optional[float] = None

    lifecycle_state: str = "DRAFT"

    created_at: datetime = field(
        default_factory=lambda:
        datetime.now(timezone.utc)
    )


    @classmethod
    def create(
        cls,
        dimensions: Dict[str, Any],
        evidence_refs=None,
        metadata=None,
        provenance=None,
    ):
        """
        Factory method enforcing identity creation.
        """

        return cls(
            context_id=str(uuid4()),

            dimensions=dimensions,

            evidence_refs=evidence_refs or [],

            metadata=metadata or {},

            provenance=provenance or {},
        )


    def with_confidence(
        self,
        confidence: float,
    ):
        """
        Return updated immutable context.
        """

        return GovernanceContext(
            context_id=self.context_id,
            dimensions=self.dimensions,
            metadata=self.metadata,
            evidence_refs=self.evidence_refs,
            provenance=self.provenance,
            confidence=confidence,
            lifecycle_state=self.lifecycle_state,
            created_at=self.created_at,
        )
