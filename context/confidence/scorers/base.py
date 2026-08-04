"""
Base class for dimension scorers.
"""

from abc import ABC, abstractmethod
from typing import Dict, Any, List, Tuple


class DimensionScorer(ABC):
    """Base class for all dimension‑specific scorers."""

    @abstractmethod
    def score(
        self,
        context: Dict[str, Any],
        inference_trace: List[Dict[str, Any]],
        policy: "ConfidencePolicy",  # forward reference; we can import at runtime
        registry=None,
    ) -> Tuple[float, List[Dict[str, Any]]]:
        """
        Compute a score (0–1) and a trace (list of factor dicts) for this dimension.
        """
        ...
