"""
Uncertainty – quantitative representation of epistemic ambiguity.
Provides operations for combining, propagating, and managing uncertainty
in accordance with PLANE 0 – FOUNDATION constitutional axioms.
"""

from dataclasses import dataclass
from typing import Optional, List, Tuple
from .epistemic_state import EpistemicState
from .confidence import Confidence


@dataclass(frozen=True)
class UncertaintyProfile:
    """
    Represents epistemic uncertainty as a value in [0.0, 1.0].
    Immutable and bounded, with 0.0 = complete certainty, 1.0 = complete ignorance.
    """

    value: float

    def __post_init__(self):
        if not 0.0 <= self.value <= 1.0:
            raise ValueError("Uncertainty must be between 0.0 and 1.0")

    def __float__(self) -> float:
        return self.value

    @classmethod
    def from_confidence(cls, confidence: float) -> "UncertaintyProfile":
        """
        Derive uncertainty as 1 - confidence.
        """
        return cls(1.0 - confidence)

    @classmethod
    def from_confidence_obj(cls, confidence: Confidence) -> "UncertaintyProfile":
        """
        Derive uncertainty from a Confidence instance.
        """
        return cls(1.0 - float(confidence))

    @classmethod
    def from_state(cls, state: EpistemicState, midpoint: bool = True) -> "UncertaintyProfile":
        """
        Create uncertainty from an epistemic state.
        If midpoint=True, use the midpoint of the state's confidence range
        to compute uncertainty; otherwise use the lower bound.
        """
        min_c, max_c = EpistemicState.confidence_range(state)
        conf = (min_c + max_c) / 2 if midpoint else min_c
        return cls(1.0 - conf)

    def to_confidence(self) -> Confidence:
        """
        Convert this uncertainty to a Confidence value (1 - uncertainty).
        """
        return Confidence(1.0 - self.value)

    def combine(self, other: "UncertaintyProfile", method: str = "average") -> "UncertaintyProfile":
        """
        Combine this uncertainty with another uncertainty.
        Supported methods:
          - 'average' : arithmetic mean
          - 'max'     : take the maximum (worst‑case)
          - 'min'     : take the minimum (best‑case)
          - 'product' : multiplicative combination (assuming independent)
        """
        if method == "average":
            return UncertaintyProfile((self.value + other.value) / 2)
        elif method == "max":
            return UncertaintyProfile(max(self.value, other.value))
        elif method == "min":
            return UncertaintyProfile(min(self.value, other.value))
        elif method == "product":
            return UncertaintyProfile(self.value * other.value)
        else:
            raise ValueError(f"Unsupported combine method: {method}")

    def decay(self, factor: float, maximum: Optional[float] = 1.0) -> "UncertaintyProfile":
        """
        Increase uncertainty (decay of confidence) by a factor.
        - factor: multiplier in [1.0, ∞). New = min(value * factor, maximum).
        - maximum: cap (default 1.0).
        """
        if factor < 1.0:
            raise ValueError("Decay factor must be >= 1.0 (uncertainty increases)")
        new_value = min(self.value * factor, maximum)
        return UncertaintyProfile(new_value)

    def reduce(self, factor: float, minimum: float = 0.0) -> "UncertaintyProfile":
        """
        Reduce uncertainty (gain confidence) by a factor.
        - factor: multiplier in (0.0, 1.0]. New = max(value * factor, minimum).
        - minimum: floor (default 0.0).
        """
        if not 0.0 <= factor <= 1.0:
            raise ValueError("Reduction factor must be between 0.0 and 1.0")
        new_value = max(self.value * factor, minimum)
        return UncertaintyProfile(new_value)

    @classmethod
    def aggregate(cls, uncertainties: List["UncertaintyProfile"], method: str = "average") -> "UncertaintyProfile":
        """
        Aggregate a list of uncertainties using the specified method.
        Supported methods: 'average', 'max', 'min', 'product' (as in combine).
        """
        if not uncertainties:
            raise ValueError("List of uncertainties cannot be empty")
        if method == "average":
            avg = sum(u.value for u in uncertainties) / len(uncertainties)
            return cls(avg)
        elif method == "max":
            return cls(max(u.value for u in uncertainties))
        elif method == "min":
            return cls(min(u.value for u in uncertainties))
        elif method == "product":
            prod = 1.0
            for u in uncertainties:
                prod *= u.value
            return cls(prod)
        else:
            raise ValueError(f"Unsupported aggregate method: {method}")

    def is_ambiguous(self, threshold: float = 0.5) -> bool:
        """
        Check if uncertainty exceeds a given threshold, indicating high ambiguity.
        """
        return self.value >= threshold

    def to_entropy_bits(self) -> float:
        """
        Approximate information entropy in bits for a binary belief.
        Only meaningful when interpreted as probability of being wrong.
        Uses Shannon entropy: H = -p*log2(p) - (1-p)*log2(1-p)
        where p = 1 - uncertainty (i.e., confidence).
        """
        p = 1.0 - self.value  # confidence
        if p == 0.0 or p == 1.0:
            return 0.0
        import math
        return -p * math.log2(p) - (1 - p) * math.log2(1 - p)

    def __repr__(self) -> str:
        return f"UncertaintyProfile(value={self.value:.3f})"
