"""
CAMEAL Governance Confidence Calculator

Evaluates governance assurance signals attached to evidence,
knowledge objects, models, and decisions.

Dimensions assessed:
- Constitutional compliance
- Policy compliance
- Regulatory compliance
- Audit status
- Accountability traceability
- Human oversight status

This module calculates confidence only.
It does not enforce governance decisions.
"""

from dataclasses import dataclass
from typing import Dict, Any, List


@dataclass
class GovernanceConfidenceResult:
    """
    Result of governance confidence assessment.
    """

    score: float
    level: str
    factors: Dict[str, float]
    gaps: List[str]
    passed: bool

    def to_dict(self):
        return {
            "score": self.score,
            "level": self.level,
            "factors": self.factors,
            "gaps": self.gaps,
            "passed": self.passed,
        }


class GovernanceConfidence:

    """
    Calculates governance confidence.

    Expected input:

    governance:
        constitutional_compliance: true
        policy_compliance: true
        regulatory_compliance: true
        audit_status: completed
        accountability_record: true
        human_review: completed

    """

    WEIGHTS = {

        "constitutional_compliance": 0.25,

        "policy_compliance": 0.15,

        "regulatory_compliance": 0.20,

        "audit_status": 0.15,

        "accountability_traceability": 0.15,

        "human_oversight": 0.10,
    }


    def evaluate(
        self,
        evidence: Dict[str, Any]
    ) -> GovernanceConfidenceResult:

        governance = evidence.get(
            "governance",
            {}
        )

        factors = {}
        gaps = []


        factors[
            "constitutional_compliance"
        ] = self._boolean_score(
            governance.get(
                "constitutional_compliance"
            )
        )

        factors[
            "policy_compliance"
        ] = self._boolean_score(
            governance.get(
                "policy_compliance"
            )
        )


        factors[
            "regulatory_compliance"
        ] = self._boolean_score(
            governance.get(
                "regulatory_compliance"
            )
        )


        factors[
            "audit_status"
        ] = self._audit_score(
            governance.get(
                "audit_status"
            )
        )


        factors[
            "accountability_traceability"
        ] = self._boolean_score(
            governance.get(
                "accountability_record"
            )
        )


        factors[
            "human_oversight"
        ] = self._review_score(
            governance.get(
                "human_review"
            )
        )


        # Weighted aggregation

        score = sum(
            factors[key] * weight
            for key, weight
            in self.WEIGHTS.items()
        )


        # Identify governance gaps

        for factor, value in factors.items():

            if value < 0.5:
                gaps.append(
                    f"Missing or weak governance control: {factor}"
                )


        return GovernanceConfidenceResult(
            score=round(score, 3),
            level=self._confidence_level(score),
            factors=factors,
            gaps=gaps,
            passed=score >= 0.75
        )


    def _boolean_score(
        self,
        value
    ) -> float:

        if value is True:
            return 1.0

        if value is False:
            return 0.0

        return 0.5


    def _audit_score(
        self,
        status
    ) -> float:

        mapping = {

            "completed": 1.0,

            "verified": 1.0,

            "in_progress": 0.5,

            "pending": 0.3,

            "failed": 0.0,

        }

        return mapping.get(
            status,
            0.5
        )


    def _review_score(
        self,
        status
    ) -> float:

        mapping = {

            "approved": 1.0,

            "completed": 1.0,

            "reviewed": 0.8,

            "pending": 0.4,

            "not_required": 0.7,

        }

        return mapping.get(
            status,
            0.3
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
