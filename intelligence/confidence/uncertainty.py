"""
CAMEAL Uncertainty Framework

Handles uncertainty representation, classification,
and propagation across evidence and analytical outputs.

Uncertainty is distinct from confidence:

Confidence:
    "How much do we trust this result?"

Uncertainty:
    "What factors could make this result wrong?"

"""

from dataclasses import dataclass, field
from enum import Enum
from typing import Dict, List, Optional


class UncertaintyType(Enum):
    """
    Categories of uncertainty in CAMEAL.
    """

    SOURCE = "source"
    METHOD = "method"
    CONTEXT = "context"
    TEMPORAL = "temporal"
    MEASUREMENT = "measurement"
    MODEL = "model"
    RETRIEVAL = "retrieval"
    REASONING = "reasoning"
    HUMAN = "human"


class UncertaintySeverity(Enum):
    """
    Impact level of uncertainty.
    """

    LOW = "low"
    MODERATE = "moderate"
    HIGH = "high"
    CRITICAL = "critical"


@dataclass
class UncertaintyFactor:
    """
    Represents one uncertainty contributor.
    """

    type: UncertaintyType

    description: str

    severity: UncertaintySeverity

    score: float
    """
    Numeric uncertainty level.

    0.0 = no uncertainty
    1.0 = maximum uncertainty
    """

    source: Optional[str] = None

    mitigation: Optional[str] = None


@dataclass
class UncertaintyProfile:
    """
    Complete uncertainty assessment.
    """

    overall_uncertainty: float

    factors: List[UncertaintyFactor] = field(
        default_factory=list
    )

    confidence_impact: float = 0.0


    def add_factor(
        self,
        factor: UncertaintyFactor
    ):
        self.factors.append(factor)


    def to_dict(self):

        return {
            "overall_uncertainty":
                self.overall_uncertainty,

            "confidence_impact":
                self.confidence_impact,

            "factors": [
                {
                    "type": factor.type.value,
                    "description": factor.description,
                    "severity": factor.severity.value,
                    "score": factor.score,
                    "source": factor.source,
                    "mitigation": factor.mitigation,
                }
                for factor in self.factors
            ]
        }


class UncertaintyEngine:
    """
    Evaluates and aggregates uncertainty.

    Used by:
    - ConfidenceEngine
    - Reasoning Engine
    - Prediction Engine
    - Decision Intelligence
    """

    def __init__(
        self,
        threshold: float = 0.5
    ):

        self.threshold = threshold


    def calculate(
        self,
        factors: List[UncertaintyFactor]
    ) -> UncertaintyProfile:

        if not factors:

            return UncertaintyProfile(
                overall_uncertainty=0.0
            )


        scores = [
            factor.score
            for factor in factors
        ]


        overall = round(
            sum(scores) / len(scores),
            3
        )


        return UncertaintyProfile(
            overall_uncertainty=overall,
            factors=factors,
            confidence_impact=round(
                1 - overall,
                3
            )
        )


    def identify_high_risk(
        self,
        profile: UncertaintyProfile
    ) -> List[UncertaintyFactor]:

        return [
            factor
            for factor in profile.factors
            if factor.score >= self.threshold
        ]
