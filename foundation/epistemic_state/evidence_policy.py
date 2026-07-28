"""
EvidencePolicy – constitutional evidence governance.

Responsible for:
- evidence structure validation
- evidence quality assessment
- epistemic transition evidence requirements
- explainable governance decisions

Authority:
constitution/epistemic_rules.yaml
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, Optional, List

from .epistemic_state import EpistemicState
from .confidence import Confidence
from .transition import EpistemicTransition


# ============================================================
# VALIDATION RESULT
# ============================================================

@dataclass
class EvidenceDecision:
    """
    Explainable evidence governance decision.
    """

    allowed: bool

    score: float = 0.0

    reasons: List[str] = field(
        default_factory=list
    )

    missing_requirements: List[str] = field(
        default_factory=list
    )


# ============================================================
# EVIDENCE POLICY
# ============================================================

class EvidencePolicy:
    """
    Evidence governance rules for epistemic promotion.

    Evidence does not prove truth.
    Evidence determines whether a claim
    satisfies governance requirements.
    """


    REQUIRED_FIELDS = {

        "source":
            str,

        "timestamp":
            str,

        "data":
            object,

        "provenance":
            dict,
    }


    QUALITY_WEIGHTS = {

        "provenance":
            0.30,

        "authority":
            0.25,

        "methodology":
            0.20,

        "completeness":
            0.15,

        "freshness":
            0.10,
    }



    # ========================================================
    # STRUCTURE VALIDATION
    # ========================================================

    @classmethod
    def validate_structure(
        cls,
        evidence: Dict[str, Any]
    ) -> EvidenceDecision:


        errors = []

        missing = []


        if not isinstance(
            evidence,
            dict
        ):

            return EvidenceDecision(
                allowed=False,
                reasons=[
                    "Evidence must be a dictionary"
                ]
            )


        for field_name, expected in cls.REQUIRED_FIELDS.items():

            if field_name not in evidence:

                missing.append(
                    field_name
                )

            elif not isinstance(
                evidence[field_name],
                expected
            ):

                errors.append(
                    f"{field_name} has invalid type"
                )


        return EvidenceDecision(

            allowed=(
                not errors
                and
                not missing
            ),

            reasons=errors,

            missing_requirements=missing
        )


    # ========================================================
    # QUALITY SCORING
    # ========================================================

    @classmethod
    def assess_quality(
        cls,
        evidence: Dict[str, Any]
    ) -> float:


        if not isinstance(
            evidence,
            dict
        ):

            return 0.0


        score = 0.0


        if "provenance" in evidence:

            score += cls.QUALITY_WEIGHTS[
                "provenance"
            ]


        if evidence.get(
            "authority"
        ):

            score += cls.QUALITY_WEIGHTS[
                "authority"
            ]


        if evidence.get(
            "methodology"
        ):

            score += cls.QUALITY_WEIGHTS[
                "methodology"
            ]


        if evidence.get(
            "data"
        ):

            score += cls.QUALITY_WEIGHTS[
                "completeness"
            ]


        if evidence.get(
            "timestamp"
        ):

            score += cls.QUALITY_WEIGHTS[
                "freshness"
            ]


        return min(
            score,
            1.0
        )



    # ========================================================
    # STATE REQUIREMENTS
    # ========================================================

    @classmethod
    def required_for_state(
        cls,
        state: EpistemicState
    ) -> List[str]:


        requirements = {


            EpistemicState.UNKNOWN:
                [],


            EpistemicState.HYPOTHESIS:
                [],


            EpistemicState.SUPPORTED:
                [
                    "source"
                ],


            EpistemicState.VERIFIED:
                [
                    "source",
                    "timestamp",
                    "data",
                    "provenance"
                ],


            EpistemicState.ESTABLISHED:
                [
                    "source",
                    "timestamp",
                    "data",
                    "provenance",
                    "authority"
                ],


            EpistemicState.INVALIDATED:
                [
                    "reason",
                    "contradiction"
                ]
        }


        return requirements.get(
            state,
            []
        )



    # ========================================================
    # STATE EVIDENCE CHECK
    # ========================================================

    @classmethod
    def validate_state_evidence(
        cls,
        state: EpistemicState,
        evidence: Optional[Dict[str, Any]]
    ) -> EvidenceDecision:


        if state == EpistemicState.UNKNOWN:

            return EvidenceDecision(
                allowed=True
            )


        if evidence is None:

            return EvidenceDecision(
                allowed=False,
                reasons=[
                    "Evidence required"
                ],
                missing_requirements=
                    cls.required_for_state(state)
            )


        missing = []

        for requirement in cls.required_for_state(state):

            if requirement not in evidence:

                missing.append(
                    requirement
                )


        score = cls.assess_quality(
            evidence
        )


        return EvidenceDecision(

            allowed=not missing,

            score=score,

            missing_requirements=missing,

            reasons=[
                "Missing required evidence fields"
            ]
            if missing else []
        )



    # ========================================================
    # TRANSITION GOVERNANCE
    # ========================================================

    @classmethod
    def supports_transition(
        cls,
        from_state: EpistemicState,
        to_state: EpistemicState,
        evidence: Optional[Dict[str, Any]],
        confidence: Optional[Confidence] = None,
    ) -> EvidenceDecision:


        reasons = []


        # Structural transition check

        if not EpistemicTransition.can_transition(
            from_state,
            to_state
        ):

            return EvidenceDecision(

                allowed=False,

                reasons=[
                    f"Invalid transition {from_state}->{to_state}"
                ]
            )



        evidence_check = cls.validate_state_evidence(
            to_state,
            evidence
        )


        if not evidence_check.allowed:

            reasons.extend(
                evidence_check.reasons
            )



        # Confidence requirement

        if confidence:

            if not confidence.validate_for_state(
                to_state
            ):

                reasons.append(
                    "Confidence does not satisfy target epistemic state"
                )


        elif to_state in {
            EpistemicState.VERIFIED,
            EpistemicState.ESTABLISHED
        }:

            reasons.append(
                "Confidence required for advanced epistemic states"
            )



        return EvidenceDecision(

            allowed=(
                not reasons
                and
                evidence_check.allowed
            ),

            score=evidence_check.score,

            reasons=reasons,

            missing_requirements=
                evidence_check.missing_requirements
        )
