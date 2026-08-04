"""
CAMEAL Context Kernel - Governance Context Model

Defines the immutable GovernanceContext contract.

A GovernanceContext represents a validated contextual
state constructed from evidence, knowledge, inference,
and assessment processes.

The model stores state only.
It does not execute:
- inference
- governance decisions
- policy evaluation
- adaptation
"""

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Dict, List, Optional, Any
from uuid import UUID, uuid4

from .metadata import Metadata
from .provenance import Provenance
from .confidence import ConfidenceResult
from .lifecycle import LifecycleState
from .evidence import Evidence


@dataclass(frozen=True)
class GovernanceContext:
    """
    Immutable context representation.

    Every context instance must be:
    - identifiable
    - traceable
    - assessable
    - lifecycle controlled
    """

    context_id: UUID = field(default_factory=uuid4)

    name: str = ""

    # CAMEAL context dimensions
    spatial: Optional[Dict[str, Any]] = None
    temporal: Optional[Dict[str, Any]] = None
    jurisdictional: Optional[Dict[str, Any]] = None
    institutional: Optional[Dict[str, Any]] = None
    operational: Optional[Dict[str, Any]] = None

    # Supporting evidence
    evidence: List[Evidence] = field(
        default_factory=list
    )

    # Assessment outputs
    confidence: Optional[ConfidenceResult] = None

    # Traceability
    metadata: Optional[Metadata] = None
    provenance: Optional[Provenance] = None

    # Lifecycle control
    lifecycle_state: LifecycleState = LifecycleState.DRAFT

    created_at: datetime = field(
        default_factory=lambda: datetime.now(timezone.utc)
    )

    def is_validated(self) -> bool:
        """
        Returns whether context has passed validation.
        """
        return (
            self.lifecycle_state
            == LifecycleState.VALIDATED
        )

    def has_provenance(self) -> bool:
        """
        Ensures traceability exists.
        """
        return self.provenance is not None

    def evidence_count(self) -> int:
        """
        Returns attached evidence count.
        """
        return len(self.evidence)
