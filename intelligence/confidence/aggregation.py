"""
CAMEAL Confidence Aggregation

Combines confidence dimension scores into a unified Evidence Trust
assessment.

Responsibilities
-----------------
- Aggregate confidence dimensions
- Apply configurable weights
- Compute overall trust score
- Apply confidence governance rules
- Produce explainable confidence breakdown

Does NOT
---------
- Compute individual confidence dimensions
- Validate evidence content
- Perform reasoning
"""

from dataclasses import dataclass, field
from enum import Enum
from typing import Dict, List


class ConfidenceDimension(str, Enum):
    """
    Controlled confidence dimensions used by CAMEAL.
    """

    SOURCE = "source"
    METHOD = "method"
    CONTEXT = "context"
    TEMPORAL = "temporal"
    VERIFICATION = "verification"
    GOVERNANCE = "governance"
    ANALYTICAL = "analytical"


class EvidenceTrustStatus(str, Enum):
    """
    Evidence lifecycle states.
    """

    APPROVED = "APPROVED"
    CONDITIONAL = "CONDITIONAL"
    HUMAN_REVIEW_REQUIRED = "HUMAN_REVIEW_REQUIRED"
    BLOCKED = "BLOCKED"


@dataclass(frozen=True)
class ConfidenceScore:
    """
    Score produced by an individual confidence evaluator.

    Example:
        Source confidence = 0.95
        Weight = 0.20
    """

    name: ConfidenceDimension
    score: float
    weight: float

    explanation: List[str] = field(
        default_factory=list
    )

    critical: bool = False

    minimum_required: float = 0.0


@dataclass(frozen=True)
class EvidenceTrust:
    """
    Final evidence trust assessment.

    Stores:
    - overall confidence
    - individual dimension scores
    - explanation
    - lifecycle status
    """

    overall: float

    status: EvidenceTrustStatus

    dimensions: Dict[
        ConfidenceDimension,
        ConfidenceScore
    ]

    strengths: List[str]

    weaknesses: List[str]

    blockers: List[str]

    def as_dict(self):

        return {

            "overall": self.overall,

            "status": self.status.value,

            "dimensions": {

                name.value: {

                    "score": value.score,

                    "weight": value.weight,

                    "critical": value.critical,

                    "minimum_required":
                        value.minimum_required,

                    "explanation":
                        value.explanation,

                }

                for name, value
                in self.dimensions.items()

            },

            "strengths": self.strengths,

            "weaknesses": self.weaknesses,

            "blockers": self.blockers,

        }


class ConfidenceAggregator:
    """
    Aggregates CAMEAL confidence dimensions.
    """

    DEFAULT_THRESHOLDS = {

        "strong": 0.85,

        "weak": 0.60,

    }


    def __init__(
        self,
        thresholds: Dict[str, float] | None = None
    ):

        self.thresholds = (
            thresholds
            if thresholds
            else self.DEFAULT_THRESHOLDS
        )


    def _validate_score(
        self,
        score: ConfidenceScore
    ):

        if not 0 <= score.score <= 1:

            raise ValueError(
                f"{score.name.value} score "
                "must be between 0 and 1"
            )


        if score.weight < 0:

            raise ValueError(
                f"{score.name.value} "
                "weight cannot be negative"
            )


        if not 0 <= score.minimum_required <= 1:

            raise ValueError(
                "minimum_required must be "
                "between 0 and 1"
            )


    def aggregate(
        self,
        scores: Dict[
            ConfidenceDimension,
            ConfidenceScore
        ]
    ) -> EvidenceTrust:

        if not scores:

            raise ValueError(
                "No confidence scores supplied."
            )


        for score in scores.values():

            self._validate_score(score)


        total_weight = sum(
            score.weight
            for score in scores.values()
        )


        if total_weight <= 0:

            raise ValueError(
                "Total confidence weight "
                "must be positive."
            )


        blockers = []

        weighted_score = 0.0


        for score in scores.values():

            weighted_score += (
                score.score *
                score.weight
            )


            if (
                score.critical
                and
                score.score <
                score.minimum_required
            ):

                blockers.append(
                    f"{score.name.value} confidence "
                    f"below required threshold "
                    f"({score.score} < "
                    f"{score.minimum_required})"
                )


        overall = (
            weighted_score /
            total_weight
        )


        strengths = []

        weaknesses = []


        for score in scores.values():

            if (
                score.score >=
                self.thresholds["strong"]
            ):

                strengths.extend(
                    score.explanation
                )


            elif (
                score.score <=
                self.thresholds["weak"]
            ):

                weaknesses.extend(
                    score.explanation
                )


        status = self._determine_status(
            overall,
            blockers
        )


        return EvidenceTrust(

            overall=round(
                overall,
                3
            ),

            status=status,

            dimensions=scores,

            strengths=strengths,

            weaknesses=weaknesses,

            blockers=blockers,

        )


    def _determine_status(
        self,
        overall: float,
        blockers: List[str]
    ) -> EvidenceTrustStatus:

        if blockers:

            return EvidenceTrustStatus.BLOCKED


        if overall >= 0.85:

            return EvidenceTrustStatus.APPROVED


        if overall >= 0.70:

            return EvidenceTrustStatus.CONDITIONAL


        return EvidenceTrustStatus.HUMAN_REVIEW_REQUIRED
