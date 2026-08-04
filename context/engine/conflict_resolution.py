"""
CAMEAL Context Conflict Resolution Engine

Purpose:
    Resolves conflicting context assertions while preserving:
    - provenance
    - authority hierarchy
    - alternatives
    - auditability
    - human accountability

Design principle:

    Detect != Resolve

    Validators identify conflicts.
    This engine governs resolution decisions.

"""

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Dict, List, Any, Optional
from uuid import uuid4
import copy


# ============================================================
# Conflict Models
# ============================================================

@dataclass
class ContextConflict:

    dimension: str

    values: List[Dict[str, Any]]

    conflict_type: str

    conflict_id: str = field(
        default_factory=lambda: str(uuid4())
    )

    severity: str = "medium"

    created_at: str = field(
        default_factory=lambda:
            datetime.now(timezone.utc).isoformat()
    )

    dimensions: List[str] = field(
        default_factory=list
    )


@dataclass
class ConflictResolution:

    conflict_id: str

    status: str

    action: str

    resolved_value: Optional[Any] = None

    confidence: float = 0.0

    rationale: str = ""

    alternatives_considered: List[Any] = field(
        default_factory=list
    )

    requires_human_review: bool = False

    created_at: str = field(
        default_factory=lambda:
            datetime.now(timezone.utc).isoformat()
    )


# ============================================================
# Engine
# ============================================================

class ConflictResolutionEngine:
    """
    Governance engine for resolving context conflicts.
    """

    CONFLICT_TYPES = {

        "value_mismatch",

        "authority_conflict",

        "temporal_overlap",

        "jurisdiction_collision",

        "institutional_disagreement",

        "duplicate_assertion",

        "semantic_conflict",

        "provenance_conflict"

    }


    def __init__(
        self,
        policies,
        provenance,
        validator,
        escalation_service=None,
        learning_service=None
    ):

        self.policies = policies or {}

        self.provenance = provenance

        self.validator = validator

        self.escalation_service = (
            escalation_service
        )

        self.learning_service = (
            learning_service
        )


    # ========================================================
    # Detection
    # ========================================================

    def detect_conflicts(
        self,
        context_candidates: List[Dict]
    ) -> List[ContextConflict]:

        conflicts = []

        grouped = (
            self._group_context(
                context_candidates
            )
        )


        for dimension, values in grouped.items():

            if self._has_conflict(values):

                conflicts.append(

                    ContextConflict(

                        dimension=dimension,

                        values=values,

                        conflict_type=(
                            "value_mismatch"
                        ),

                        severity=(
                            self._calculate_severity(
                                values
                            )
                        ),

                        dimensions=[
                            dimension
                        ]

                    )

                )


        return conflicts


    # ========================================================
    # Resolution
    # ========================================================

    def resolve(
        self,
        conflict: ContextConflict
    ) -> ConflictResolution:


        policy = (
            self.policies.get(
                conflict.dimension
            )
        )


        if not policy:

            return self.escalate(
                conflict
            )


        ranked = (
            self._rank_candidates(
                conflict.values,
                policy
            )
        )


        winner = ranked[0]


        confidence = (
            winner.get(
                "confidence",
                0
            )
        )


        if confidence < policy.get(
            "minimum_confidence",
            0.85
        ):

            return self.escalate(
                conflict
            )


        resolution = (

            self._create_resolution(
                conflict,
                winner,
                ranked
            )

        )


        self._record_provenance(
            conflict,
            resolution
        )


        self._notify_learning(
            conflict,
            resolution
        )


        return resolution


    # ========================================================
    # Candidate Ranking
    # ========================================================

    def _rank_candidates(
        self,
        candidates,
        policy
    ):

        ranked = []


        for candidate in candidates:

            item = copy.deepcopy(
                candidate
            )


            score = (

                policy.get(
                    "authority_weight",
                    0.5
                )
                *
                self._authority_score(
                    item
                )

                +

                policy.get(
                    "freshness_weight",
                    0.2
                )
                *
                self._freshness_score(
                    item
                )

                +

                policy.get(
                    "quality_weight",
                    0.3
                )
                *
                self._quality_score(
                    item
                )

            )


            item["resolution_score"] = (
                round(score, 4)
            )


            ranked.append(
                item
            )


        return sorted(
            ranked,
            key=lambda x:
                x["resolution_score"],
            reverse=True
        )


    # ========================================================
    # Resolution Creation
    # ========================================================

    def _create_resolution(
        self,
        conflict,
        winner,
        ranked
    ):


        return ConflictResolution(

            conflict_id=(
                conflict.conflict_id
            ),

            status="resolved",

            action=(
                "policy_based_resolution"
            ),

            resolved_value=(
                winner.get(
                    "value"
                )
            ),

            confidence=(
                winner.get(
                    "confidence",
                    0
                )
            ),

            rationale=(

                "Selected candidate based on "
                "authority, freshness and quality."

            ),

            alternatives_considered=(
                ranked
            )

        )


    # ========================================================
    # Escalation
    # ========================================================

    def escalate(
        self,
        conflict
    ):


        if self.escalation_service:

            return (
                self.escalation_service.create(
                    conflict
                )
            )


        return ConflictResolution(

            conflict_id=(
                conflict.conflict_id
            ),

            status="escalated",

            action=(
                "human_review_required"
            ),

            confidence=0,

            rationale=(
                "No safe autonomous resolution."
            ),

            requires_human_review=True

        )


    # ========================================================
    # Provenance
    # ========================================================

    def _record_provenance(
        self,
        conflict,
        resolution
    ):


        if not self.provenance:

            return


        record = {

            "event":
                "context_conflict_resolution",

            "conflict_id":
                conflict.conflict_id,

            "resolution":
                resolution.action,

            "winner":
                resolution.resolved_value,

            "confidence":
                resolution.confidence,

            "timestamp":
                datetime.now(
                    timezone.utc
                ).isoformat()

        }


        self.provenance.record(
            record
        )


    # ========================================================
    # Learning Loop
    # ========================================================

    def _notify_learning(
        self,
        conflict,
        resolution
    ):


        if not self.learning_service:

            return


        self.learning_service.record(

            {
                "conflict":
                    conflict,

                "resolution":
                    resolution
            }

        )


    # ========================================================
    # Utilities
    # ========================================================

    def _group_context(
        self,
        contexts
    ):

        grouped = {}


        for item in contexts:

            key = (
                item.get(
                    "dimension"
                )
            )


            grouped.setdefault(
                key,
                []
            ).append(
                item
            )


        return grouped


    def _has_conflict(
        self,
        values
    ):

        unique_values = {

            str(
                value.get(
                    "value"
                )
            )

            for value in values

        }


        return len(
            unique_values
        ) > 1


    def _calculate_severity(
        self,
        values
    ):


        authorities = [

            v.get(
                "authority_score",
                0
            )

            for v in values

        ]


        if max(
            authorities
        ) - min(
            authorities
        ) > 0.7:

            return "high"


        return "medium"


    def _authority_score(
        self,
        candidate
    ):

        return candidate.get(
            "authority_score",
            0
        )


    def _freshness_score(
        self,
        candidate
    ):

        return candidate.get(
            "freshness_score",
            0
        )


    def _quality_score(
        self,
        candidate
    ):

        return candidate.get(
            "quality_score",
            0
        )
