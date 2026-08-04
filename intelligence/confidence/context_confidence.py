"""
CAMEAL Context Confidence Calculator

Evaluates confidence that evidence has sufficient contextual
information for interpretation and decision-making.

This module does NOT:
- Resolve context
- Infer missing context
- Validate registry compliance

Those responsibilities belong to:
- context/engine/
- context/validators/

This module scores context quality.
"""

from typing import Dict, Any, List


class ContextConfidenceResult:
    """
    Structured result for context confidence assessment.
    """

    def __init__(
        self,
        score: float,
        dimensions: Dict[str, float],
        warnings: List[str] | None = None
    ):
        self.score = score
        self.dimensions = dimensions
        self.warnings = warnings or []

    def to_dict(self):

        return {
            "score": self.score,
            "dimensions": self.dimensions,
            "warnings": self.warnings,
        }


class ContextConfidence:

    """
    Calculates Context Confidence.

    Expected input:

    {
        "spatial": {},
        "temporal": {},
        "jurisdictional": {},
        "institutional": {},
        "operational": {},
        "environmental": {}
    }

    """

    REQUIRED_DIMENSIONS = [
        "spatial",
        "temporal",
        "jurisdictional",
        "institutional",
        "operational",
    ]

    OPTIONAL_DIMENSIONS = [
        "environmental"
    ]


    DEFAULT_WEIGHTS = {

        "spatial": 0.20,
        "temporal": 0.20,
        "jurisdictional": 0.20,
        "institutional": 0.15,
        "operational": 0.15,
        "environmental": 0.10,

    }


    def evaluate(
        self,
        context: Dict[str, Any]
    ) -> ContextConfidenceResult:

        scores = {}
        warnings = []


        for dimension in (
            self.REQUIRED_DIMENSIONS
            + self.OPTIONAL_DIMENSIONS
        ):

            scores[dimension] = self._score_dimension(
                context.get(dimension)
            )


            if scores[dimension] < 0.5:

                warnings.append(
                    f"Low context completeness: {dimension}"
                )


        overall = self._calculate_weighted_score(
            scores
        )


        return ContextConfidenceResult(
            score=round(overall, 3),
            dimensions=scores,
            warnings=warnings
        )


    def _score_dimension(
        self,
        value: Any
    ) -> float:

        """
        Calculates completeness of a context dimension.

        Future versions may include:
        - registry match score
        - semantic similarity
        - validation result
        - uncertainty penalty
        """

        if not value:
            return 0.0


        if isinstance(value, dict):

            populated = sum(
                1
                for item in value.values()
                if item not in (None, "")
            )

            total = len(value)

            if total == 0:
                return 0.0

            return round(
                populated / total,
                3
            )


        return 0.5


    def _calculate_weighted_score(
        self,
        scores: Dict[str, float]
    ) -> float:

        total = 0
        weight = 0


        for dimension, score in scores.items():

            w = self.DEFAULT_WEIGHTS.get(
                dimension,
                0
            )

            total += score * w
            weight += w


        if weight == 0:
            return 0.0


        return total / weight
