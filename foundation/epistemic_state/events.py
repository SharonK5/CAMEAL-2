"""
Epistemic Events – immutable audit records.

Plane 0 Foundation primitive.

Captures:
- epistemic state changes
- confidence changes
- evidence references
- actor accountability
- reasoning lineage

Events are append-only.
They do not enforce policy.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any, Dict, Optional
from uuid import UUID, uuid4

from .epistemic_state import EpistemicState


# ============================================================
# BASE EVENT
# ============================================================

@dataclass(frozen=True)
class EpistemicEvent:
    """
    Base immutable epistemic event.
    """

    event_id: UUID = field(
        default_factory=uuid4
    )

    timestamp: datetime = field(
        default_factory=lambda:
            datetime.now(timezone.utc)
    )

    entity_id: Optional[UUID] = None

    actor: Optional[str] = None

    reason: Optional[str] = None



# ============================================================
# STATE TRANSITION EVENT
# ============================================================

@dataclass(frozen=True)
class EpistemicTransitionEvent(EpistemicEvent):
    """
    Records movement between epistemic states.
    """

    previous_state: EpistemicState = (
        EpistemicState.UNKNOWN
    )

    new_state: EpistemicState = (
        EpistemicState.UNKNOWN
    )

    confidence: Optional[float] = None

    evidence_reference: Optional[
        Dict[str, Any]
    ] = None

    metadata: Dict[str, Any] = field(
        default_factory=dict
    )


# ============================================================
# CONFIDENCE UPDATE EVENT
# ============================================================

@dataclass(frozen=True)
class ConfidenceUpdateEvent(EpistemicEvent):
    """
    Records confidence changes without
    changing epistemic state.
    """

    previous_confidence: float = 0.0

    new_confidence: float = 0.0

    basis: Dict[str, Any] = field(
        default_factory=dict
    )



# ============================================================
# EVIDENCE ATTACHMENT EVENT
# ============================================================

@dataclass(frozen=True)
class EvidenceAttachedEvent(EpistemicEvent):
    """
    Records new supporting evidence.
    """

    evidence_id: Optional[str] = None

    evidence_type: Optional[str] = None

    provenance: Dict[str, Any] = field(
        default_factory=dict
    )



# ============================================================
# INVALIDATION EVENT
# ============================================================

@dataclass(frozen=True)
class KnowledgeInvalidatedEvent(EpistemicEvent):
    """
    Records invalidation of previously accepted knowledge.
    """

    previous_state: EpistemicState = (
        EpistemicState.UNKNOWN
    )

    contradiction: Dict[str, Any] = field(
        default_factory=dict
    )

    replacement_reference: Optional[str] = None
