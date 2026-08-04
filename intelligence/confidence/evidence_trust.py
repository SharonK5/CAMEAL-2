"""
CAMEAL Evidence Trust Model

Defines the structured trust representation generated from
multi-dimensional confidence evaluation.

Evidence Trust combines:
- Source Confidence
- Method Confidence
- Context Confidence
- Temporal Confidence
- Verification Confidence
- Governance Confidence
- Analytical Confidence

This module does not calculate confidence.
Calculation belongs to the confidence engine.
"""

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Dict, List, Optional


@dataclass
class ConfidenceScore:
    """
    Represents an individual confidence dimension.
    """

    dimension: str
    score: float

    explanation: List[str] = field(
        default_factory=list
    )

    metadata: Dict = field(
        default_factory=dict
    )

    def is_valid(self) -> bool:
        """
        Ensures confidence scores remain within range.
        """
        return 0.0 <= self.score <= 1.0


@dataclass
class EvidenceTrust:
    """
    Complete trust profile for an evidence object.
    """

    evidence_id: str

    overall_score: float

    confidence_dimensions: Dict[
        str,
        ConfidenceScore
    ] = field(
        default_factory=dict
    )

    created_at: str = field(
        default_factory=lambda:
        datetime.now(timezone.utc)
        .isoformat()
    )

    evaluator: Optional[str] = None

    version: str = "1.0.0"


    def add_dimension(
        self,
        confidence: ConfidenceScore
    ):
        """
        Adds or updates a confidence dimension.
        """

        if not confidence.is_valid():
            raise ValueError(
                f"Invalid confidence score: "
                f"{confidence.score}"
            )

        self.confidence_dimensions[
            confidence.dimension
        ] = confidence


    def get_score(
        self,
        dimension: str
    ) -> Optional[float]:
        """
        Retrieves a confidence dimension score.
        """

        result = self.confidence_dimensions.get(
            dimension
        )

        return (
            result.score
            if result
            else None
        )


    def weakest_dimension(
        self
    ) -> Optional[ConfidenceScore]:
        """
        Identifies the lowest confidence area.
        Useful for escalation and improvement.
        """

        if not self.confidence_dimensions:
            return None

        return min(
            self.confidence_dimensions.values(),
            key=lambda x: x.score
        )


    def strongest_dimension(
        self
    ) -> Optional[ConfidenceScore]:
        """
        Identifies strongest confidence area.
        """

        if not self.confidence_dimensions:
            return None

        return max(
            self.confidence_dimensions.values(),
            key=lambda x: x.score
        )


    def requires_review(
        self,
        threshold: float = 0.70
    ) -> bool:
        """
        Determines whether evidence requires
        human review.
        """

        return self.overall_score < threshold


    def to_dict(
        self
    ) -> Dict:

        return {
            "evidence_id": self.evidence_id,
            "overall_score": self.overall_score,

            "confidence_dimensions": {
                key: {
                    "score": value.score,
                    "explanation": value.explanation,
                    "metadata": value.metadata,
                }

                for key, value
                in self.confidence_dimensions.items()
            },

            "created_at": self.created_at,
            "evaluator": self.evaluator,
            "version": self.version,
        }
