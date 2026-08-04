"""
CAMEAL Analytical Confidence Module

Evaluates confidence in AI-driven analytical processes.

Dimensions:
    - Retrieval confidence
    - Model confidence
    - Reasoning confidence
    - Prediction confidence
    - Explanation confidence

This module does NOT evaluate:
    - Source credibility
    - Provenance
    - Evidence quality

Those belong to evidence confidence.
"""

from dataclasses import dataclass, field
from typing import Dict, Any, List


@dataclass
class AnalyticalConfidenceResult:
    """
    Result of analytical confidence evaluation.
    """

    score: float

    dimensions: Dict[str, float] = field(
        default_factory=dict
    )

    warnings: List[str] = field(
        default_factory=list
    )

    explanation: List[str] = field(
        default_factory=list
    )

    def to_dict(self) -> Dict[str, Any]:
        return {
            "score": self.score,
            "dimensions": self.dimensions,
            "warnings": self.warnings,
            "explanation": self.explanation,
        }


class AnalyticalConfidenceValidator:
    """
    Calculates confidence of analytical outputs.

    Expected input:

    {
        "retrieval": {
            "similarity_score": 0.91,
            "source_count": 5
        },

        "model": {
            "confidence": 0.87
        },

        "reasoning": {
            "rule_matches": 8,
            "contradictions": 0
        },

        "prediction": {
            "probability": 0.82
        },

        "explanation": {
            "completeness": 0.90
        }
    }
    """

    DEFAULT_WEIGHTS = {

        "retrieval": 0.25,

        "model": 0.20,

        "reasoning": 0.25,

        "prediction": 0.15,

        "explanation": 0.15,
    }


    def __init__(
        self,
        weights: Dict[str, float] | None = None
    ):

        self.weights = (
            weights
            or self.DEFAULT_WEIGHTS
        )


    def evaluate(
        self,
        analytical_context: Dict[str, Any]
    ) -> AnalyticalConfidenceResult:

        dimensions = {}
        warnings = []
        explanation = []


        dimensions["retrieval"] = (
            self._evaluate_retrieval(
                analytical_context.get(
                    "retrieval",
                    {}
                )
            )
        )


        dimensions["model"] = (
            self._evaluate_model(
                analytical_context.get(
                    "model",
                    {}
                )
            )
        )


        dimensions["reasoning"] = (
            self._evaluate_reasoning(
                analytical_context.get(
                    "reasoning",
                    {}
                )
            )
        )


        dimensions["prediction"] = (
            self._evaluate_prediction(
                analytical_context.get(
                    "prediction",
                    {}
                )
            )
        )


        dimensions["explanation"] = (
            self._evaluate_explanation(
                analytical_context.get(
                    "explanation",
                    {}
                )
            )
        )


        score = sum(
            dimensions[key]
            *
            self.weights[key]

            for key in dimensions
        )


        if score < 0.50:
            warnings.append(
                "Low analytical confidence"
            )

        if dimensions["reasoning"] < 0.60:
            warnings.append(
                "Weak reasoning support"
            )

        if dimensions["retrieval"] < 0.60:
            warnings.append(
                "Weak retrieval grounding"
            )


        if dimensions["explanation"] >= 0.80:
            explanation.append(
                "Analysis has strong explainability"
            )


        return AnalyticalConfidenceResult(
            score=round(score, 3),
            dimensions=dimensions,
            warnings=warnings,
            explanation=explanation,
        )


    def _evaluate_retrieval(
        self,
        retrieval: Dict[str, Any]
    ) -> float:

        similarity = retrieval.get(
            "similarity_score",
            0
        )

        source_count = retrieval.get(
            "source_count",
            0
        )

        source_factor = min(
            source_count / 5,
            1
        )

        return round(
            (
                similarity * 0.7
                +
                source_factor * 0.3
            ),
            3
        )


    def _evaluate_model(
        self,
        model: Dict[str, Any]
    ) -> float:

        return round(
            model.get(
                "confidence",
                0
            ),
            3
        )


    def _evaluate_reasoning(
        self,
        reasoning: Dict[str, Any]
    ) -> float:

        matches = reasoning.get(
            "rule_matches",
            0
        )

        contradictions = reasoning.get(
            "contradictions",
            0
        )

        score = min(
            matches / 10,
            1
        )

        score -= (
            contradictions * 0.1
        )

        return max(
            round(score, 3),
            0
        )


    def _evaluate_prediction(
        self,
        prediction: Dict[str, Any]
    ) -> float:

        return round(
            prediction.get(
                "probability",
                0
            ),
            3
        )


    def _evaluate_explanation(
        self,
        explanation: Dict[str, Any]
    ) -> float:

        return round(
            explanation.get(
                "completeness",
                0
            ),
            3
        )
