"""
EpistemicState

Constitutional vocabulary for knowledge maturity.

The enum defines WHAT states exist.
Governance policies define HOW transitions occur.
"""

from enum import Enum
from typing import Tuple, List


class EpistemicState(str, Enum):

    UNKNOWN = "UNKNOWN"
    HYPOTHESIS = "HYPOTHESIS"
    SUPPORTED = "SUPPORTED"
    VERIFIED = "VERIFIED"
    ESTABLISHED = "ESTABLISHED"
    INVALIDATED = "INVALIDATED"   # Terminal state

    @classmethod
    def ordered(cls) -> List["EpistemicState"]:
        return [
            cls.UNKNOWN,
            cls.HYPOTHESIS,
            cls.SUPPORTED,
            cls.VERIFIED,
            cls.ESTABLISHED,
            cls.INVALIDATED,
        ]

    def maturity_level(self) -> int:
        return self.ordered().index(self)

    def can_progress_to(self, target: "EpistemicState") -> bool:
        return target.maturity_level() > self.maturity_level()

    @classmethod
    def confidence_range(cls, state: "EpistemicState") -> Tuple[float, float]:
        """Return the allowable confidence interval for a given epistemic state."""
        ranges = {
            cls.UNKNOWN: (0.0, 0.0),
            cls.HYPOTHESIS: (0.0, 0.3),
            cls.SUPPORTED: (0.3, 0.6),
            cls.VERIFIED: (0.6, 0.8),
            cls.ESTABLISHED: (0.8, 1.0),
            cls.INVALIDATED: (0.0, 0.0),
        }
        return ranges.get(state, (0.0, 0.0))

    def can_transition_to(self, target: "EpistemicState") -> bool:
        """
        Check if a transition to the target state is structurally allowed.
        Uses EpistemicTransition to avoid circular import.
        """
        from .transition import EpistemicTransition
        return EpistemicTransition.can_transition(self, target)

    def __repr__(self) -> str:
        return f"EpistemicState.{self.name}"
