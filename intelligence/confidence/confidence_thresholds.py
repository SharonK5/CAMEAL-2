"""
CAMEAL Confidence Thresholds

Provides access to configurable confidence thresholds used throughout
the CAMEAL confidence framework.

Threshold values should be loaded from configuration rather than
hard-coded, allowing domain-specific and governance-specific policies.
"""

from dataclasses import dataclass, field
from typing import Dict


@dataclass(frozen=True)
class ConfidenceThresholds:
    """
    Immutable confidence threshold configuration.

    All values are normalized to the range [0.0, 1.0].
    """

    minimum: float = 0.50
    low: float = 0.60
    moderate: float = 0.75
    high: float = 0.90
    critical: float = 0.98

    dimensions: Dict[str, float] = field(default_factory=lambda: {
        "source": 0.80,
        "method": 0.75,
        "context": 0.75,
        "temporal": 0.70,
        "verification": 0.85,
        "governance": 0.90,
        "analytical": 0.70,
    })

    def __post_init__(self):
        self._validate()

    def _validate(self):
        """
        Ensure all thresholds lie within [0.0, 1.0].
        """
        values = [
            self.minimum,
            self.low,
            self.moderate,
            self.high,
            self.critical,
            *self.dimensions.values(),
        ]

        for value in values:
            if not 0.0 <= value <= 1.0:
                raise ValueError(
                    f"Invalid confidence threshold: {value}. "
                    "Expected value between 0.0 and 1.0."
                )

    def classify(self, score: float) -> str:
        """
        Convert a confidence score into a confidence level.
        """

        if score >= self.critical:
            return "critical"

        if score >= self.high:
            return "high"

        if score >= self.moderate:
            return "moderate"

        if score >= self.low:
            return "low"

        return "minimum"

    def meets_dimension_threshold(
        self,
        dimension: str,
        score: float,
    ) -> bool:
        """
        Check whether a dimension satisfies its minimum threshold.
        """

        threshold = self.dimensions.get(
            dimension,
            self.minimum,
        )

        return score >= threshold
