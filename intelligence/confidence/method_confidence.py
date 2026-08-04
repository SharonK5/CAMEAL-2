"""
CAMEAL Method Confidence Evaluator

Evaluates confidence in the methodology used to produce evidence.

Dimensions:
- Collection methodology
- Processing quality
- Validation status
- Reproducibility

This module evaluates process reliability,
not evidence truthfulness.
"""

from typing import Dict, Any, List
from dataclasses import dataclass


@dataclass
class MethodConfidenceResult:
    """
    Result of method confidence assessment.
    """

    score: float
    components: Dict[str, float]
    warnings: List[str]

    def to_dict(self):
        return {
            "score": self.score,
            "components": self.components,
            "warnings": self.warnings,
        }


class MethodConfidenceEvaluator:
    """
    Calculates confidence in evidence generation methodology.

    Expected input:

    method:
        collection_method:
        processing_pipeline:
        validation_status:
        reproducibility:
    """

    WEIGHTS = {
        "collection_methodology": 0.30,
        "processing_quality": 0.25,
        "validation_status": 0.25,
        "reproducibility": 0.20,
    }


    VALIDATION_SCORES = {
        "verified": 1.0,
        "validated": 0.9,
        "partial": 0.6,
        "unverified": 0.3,
        "failed": 0.0,
    }


    def evaluate(
        self,
        evidence: Dict[str, Any]
    ) -> MethodConfidenceResult:

        warnings = []

        method = evidence.get(
            "method",
            {}
        )


        collection_score = self._evaluate_collection(
            method
        )

        processing_score = self._evaluate_processing(
            method
        )

        validation_score = self._evaluate_validation(
            method
        )

        reproducibility_score = self._evaluate_reproducibility(
            method
        )


        components = {

            "collection_methodology":
                collection_score,

            "processing_quality":
                processing_score,

            "validation_status":
                validation_score,

            "reproducibility":
                reproducibility_score,
        }


        score = sum(
            components[key] * self.WEIGHTS[key]
            for key in components
        )


        if score < 0.5:
            warnings.append(
                "Low confidence in evidence generation method"
            )


        return MethodConfidenceResult(
            score=round(score, 3),
            components=components,
            warnings=warnings,
        )


    def _evaluate_collection(
        self,
        method: Dict[str, Any]
    ) -> float:

        collection = method.get(
            "collection_method"
        )

        if not collection:
            return 0.0


        quality_levels = {
            "standardized": 1.0,
            "documented": 0.8,
            "informal": 0.5,
            "unknown": 0.2,
        }

        return quality_levels.get(
            collection,
            0.4
        )


    def _evaluate_processing(
        self,
        method: Dict[str, Any]
    ) -> float:

        pipeline = method.get(
            "processing_pipeline"
        )

        if not pipeline:
            return 0.0


        if pipeline.get(
            "documented"
        ) and pipeline.get(
            "automated_checks"
        ):
            return 1.0


        if pipeline.get(
            "documented"
        ):
            return 0.8


        return 0.5


    def _evaluate_validation(
        self,
        method: Dict[str, Any]
    ) -> float:

        status = method.get(
            "validation_status",
            "unverified"
        )

        return self.VALIDATION_SCORES.get(
            status,
            0.3
        )


    def _evaluate_reproducibility(
        self,
        method: Dict[str, Any]
    ) -> float:

        reproducibility = method.get(
            "reproducibility",
            {}
        )

        score = 0

        if reproducibility.get(
            "documented_steps"
        ):
            score += 0.4

        if reproducibility.get(
            "available_data"
        ):
            score += 0.3

        if reproducibility.get(
            "available_code"
        ):
            score += 0.3


        return min(
            score,
            1.0
        )
