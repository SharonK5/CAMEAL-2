"""
Foundation — Epistemic Policy
Configuration rules for epistemic state management.
"""
from dataclasses import dataclass

@dataclass
class EpistemicPolicy:
    """Policy configuration for epistemic state management."""
    require_evidence: bool = True
    require_human_for: list = None  # List of status values
    decay_interval_days: int = 365
    review_interval_days: int = 180

    def __post_init__(self):
        if self.require_human_for is None:
            self.require_human_for = ["VALIDATED", "INSTITUTIONALIZED", "ACTIONABLE"]

    def requires_human(self, status: str) -> bool:
        """Check if a status requires human review."""
        return status in self.require_human_for
