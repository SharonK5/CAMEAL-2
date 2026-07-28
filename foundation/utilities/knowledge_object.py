"""
KnowledgeObject – governed knowledge primitive.

Represents information that requires:
- provenance
- evidence
- epistemic governance
- reasoning lineage
- learning lineage
- adaptation history
"""

from __future__ import annotations

from typing import Any, Dict, Optional, List
from datetime import datetime
from enum import Enum

from .entity import Entity
from ..epistemic_state import (
    EpistemicState,
    EpistemicTransition
)

from ..metadata.metadata_registry import Metadata


# ============================================================
# KNOWLEDGE TYPES & STATUS
# ============================================================

class KnowledgeType(str, Enum):
    """Categories of knowledge objects."""
    FACT = "fact"
    HYPOTHESIS = "hypothesis"
    RULE = "rule"
    MODEL = "model"
    OBSERVATION = "observation"
    INFERENCE = "inference"
    ONTOLOGY = "ontology"


class KnowledgeStatus(str, Enum):
    """High-level status for knowledge objects (complements lifecycle state)."""
    DRAFT = "draft"
    ACTIVE = "active"
    ARCHIVED = "archived"
    DEPRECATED = "deprecated"


# ============================================================
# KNOWLEDGE OBJECT
# ============================================================

class KnowledgeObject(Entity):
    """
    Governed knowledge entity.

    All AI-generated or extracted knowledge
    should pass through this boundary.
    """

    def __init__(
        self,
        namespace: str,
        provenance: Dict[str, Any],
        metadata: Metadata,
        epistemic_state: EpistemicState = EpistemicState.UNKNOWN,
        confidence: float = 0.0,
        entity_id=None,
        created_at=None,
        evidence: Optional[List[Dict[str, Any]]] = None,
        reasoning: Optional[Dict[str, Any]] = None,
        learning: Optional[Dict[str, Any]] = None,
        adaptation: Optional[Dict[str, Any]] = None,
        knowledge_type: Optional[KnowledgeType] = None,
        knowledge_status: Optional[KnowledgeStatus] = None,
    ):
        super().__init__(
            namespace=namespace,
            entity_id=entity_id,
            created_at=created_at
        )

        self._epistemic_state = epistemic_state
        self._confidence = confidence

        self._provenance = provenance.copy()
        self._metadata = metadata

        self._evidence = list(evidence or [])
        self._reasoning = reasoning or {}
        self._learning = learning or {}
        self._adaptation = adaptation or {}

        self._knowledge_type = knowledge_type
        self._knowledge_status = knowledge_status

    # =====================================================
    # EPISTEMIC GOVERNANCE
    # =====================================================

    @property
    def epistemic_state(self):
        return self._epistemic_state

    @property
    def confidence(self):
        return self._confidence

    def transition_epistemic_state(
        self,
        new_state: EpistemicState,
        confidence: float,
        actor: str
    ):
        if not EpistemicTransition.can_transition(
            self._epistemic_state,
            new_state
        ):
            raise ValueError(
                f"""
                Invalid epistemic transition:
                {self._epistemic_state}
                →
                {new_state}
                """
            )

        self._epistemic_state = new_state
        self._confidence = confidence
        self.touch()

    # =====================================================
    # PROVENANCE
    # =====================================================

    @property
    def provenance(self):
        return self._provenance.copy()

    # =====================================================
    # EVIDENCE
    # =====================================================

    @property
    def evidence(self):
        return list(self._evidence)

    def add_evidence(
        self,
        evidence_item: Dict[str, Any]
    ):
        self._evidence.append(evidence_item)
        self.touch()

    # =====================================================
    # METADATA
    # =====================================================

    @property
    def metadata(self):
        return self._metadata

    # =====================================================
    # REASONING LINEAGE
    # =====================================================

    @property
    def reasoning(self):
        return self._reasoning.copy()

    @property
    def learning(self):
        return self._learning.copy()

    @property
    def adaptation(self):
        return self._adaptation.copy()

    # =====================================================
    # OPTIONAL KNOWLEDGE TYPE / STATUS
    # =====================================================

    @property
    def knowledge_type(self):
        return self._knowledge_type

    @property
    def knowledge_status(self):
        return self._knowledge_status

    def __repr__(self):
        return (
            f"KnowledgeObject("
            f"id={self.id}, "
            f"epistemic={self.epistemic_state}, "
            f"confidence={self.confidence})"
        )
