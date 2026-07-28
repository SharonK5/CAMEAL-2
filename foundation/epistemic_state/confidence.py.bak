"""
EpistemicConfidence

Represents justified belief strength,
not statistical probability.
"""

from dataclasses import dataclass, field
from typing import Dict, Any, List
from .epistemic_state import EpistemicState   # <-- add this import if not already


@dataclass(frozen=True)
class Confidence:

    value: float

    basis: Dict[str, Any] = field(
        default_factory=dict
    )

    def __post_init__(self):
        if not 0 <= self.value <= 1:
            raise ValueError("Confidence must be between 0 and 1")

    @property
    def uncertainty(self):
        return 1 - self.value

    def supported_by(self) -> Dict[str, Any]:
        return self.basis

    def strengthen(self, increment: float):
        return Confidence(
            value=min(self.value + increment, 1.0),
            basis=self.basis
        )

    def weaken(self, decrement: float):
        return Confidence(
            value=max(self.value - decrement, 0.0),
            basis=self.basis
        )

    # === NEW METHOD ===
    def validate_for_state(self, state: EpistemicState) -> bool:
        """Check if this confidence is within the allowed range for the given epistemic state."""
        min_c, max_c = EpistemicState.confidence_range(state)
        return min_c <= self.value <= max_c
