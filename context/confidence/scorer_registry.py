"""
Registry that maps dimension names to scorer classes.
"""

from typing import Dict, Type, Optional

from .scorers import DimensionScorer, SpatialScorer


class ScorerRegistry:
    """Registry for dimension scorers."""

    def __init__(self):
        self._scorers: Dict[str, Type[DimensionScorer]] = {}
        self._register_defaults()

    def _register_defaults(self):
        """Register built‑in scorers."""
        self.register("spatial", SpatialScorer)
        # Other dimensions will fall back to a simple declared‑confidence scorer
        # (handled in aggregator if not found)

    def register(self, dimension: str, scorer_class: Type[DimensionScorer]) -> None:
        """Register a scorer for a given dimension."""
        self._scorers[dimension] = scorer_class

    def get_scorer(self, dimension: str) -> Optional[DimensionScorer]:
        """Return an instance of the scorer for the dimension, or None."""
        cls = self._scorers.get(dimension)
        return cls() if cls else None
