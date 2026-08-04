"""
CAMEAL Verification Confidence Calculator

Evaluates the degree to which evidence has been independently verified.

Verification confidence is based on:
- Human review
- Cross-source corroboration
- Expert validation
- Audit verification
- Validation completeness

This module scores verification status only.
It does not perform reviews, audits, or approvals.
"""

from dataclasses import dataclass
from typing import Dict, Any, List


@dataclass
class VerificationConfidenceResult:
    """
    Result of verification confidence evaluation.
    """

    score: float
    level: str
    factors: Dict[str, float]
    warnings: List[str]

    def to_dict(self):
        return {
            "score": self.score,
            "level": self.level,
            "factors": self.factors,
            "warnings": self.warnings,
        }


class VerificationConfidence:
    """
    Calculates verification confidence.

    Expected input:

    verification:
        human_review:
            status: approved
            reviewer_count: 2

        corroboration:
            sources_checked: 3
            agreement_rate: 0.9

        expert_validation:
            validated: true

        audit:
            completed: true

    """

    WEIGHTS = {
        "human_review": 0.30,
        "corroboration": 0.30,
        "expert_validation": 0.20,
        "audit_verification": 0.20,
    }


    def evaluate(
        self,
        verification: Dict[str, Any]
    ) -> VerificationConfidenceResult:

        warnings = []

        factors = {
            "human_review": self._human_review_score(
                verification.get("human_review")
            ),

            "corroboration": self._corroboration_score(
                verification.get("corroboration")
            ),

            "expert_validation": self._expert_score(
                verification.get("expert_validation")
            ),

            "audit_verification": self._audit_score(
                verification.get("audit")
            ),
        }


        score = sum(
            factors[key] * weight
            for key, weight in self.WEIGHTS.items()
        )


        if factors["human_review"] == 0:
            warnings.append(
                "No human verification completed"
            )

        if factors["corroboration"] < 0.5:
            warnings.append(
                "Limited cross-source corroboration"
            )

        return VerificationConfidenceResult(
            score=round(score, 3),
            level=self._confidence_level(score),
            factors=factors,
            warnings=warnings,
        )


    def _human_review_score(
        self,
        review: Dict[str, Any] | None
    ) -> float:

        if not review:
            return 0.0

        status = review.get(
            "status",
            "pending"
        )

        reviewers = review.get(
            "reviewer_count",
            0
        )

        if status == "approved" and reviewers >= 2:
            return 1.0

        if status == "approved":
            return 0.8

        if status == "in_review":
            return 0.5

        return 0.0


    def _corroboration_score(
        self,
        corroboration: Dict[str, Any] | None
    ) -> float:

        if not corroboration:
            return 0.0

        agreement = corroboration.get(
            "agreement_rate",
            0
        )

        sources = corroboration.get(
            "sources_checked",
            0
        )

        if sources == 0:
            return 0.0

        return min(
            1.0,
            agreement * min(sources / 3, 1)
        )


    def _expert_score(
        self,
        expert: Dict[str, Any] | None
    ) -> float:

        if not expert:
            return 0.0

        return (
            1.0
            if expert.get("validated") is True
            else 0.0
        )


    def _audit_score(
        self,
        audit: Dict[str, Any] | None
    ) -> float:

        if not audit:
            return 0.0

        return (
            1.0
            if audit.get("completed") is True
            else 0.0
        )


    def _confidence_level(
        self,
        score: float
    ) -> str:

        if score >= 0.85:
            return "high"

        if score >= 0.60:
            return "medium"

        return "low"
