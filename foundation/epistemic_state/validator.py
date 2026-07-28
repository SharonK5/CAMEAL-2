"""
Foundation — Epistemic Validator
Validation rules for epistemic state transitions.
"""
from datetime import datetime
from typing import Optional, Any
from knowledge.foundation.epistemic_state.epistemic_state import EpistemicState
from knowledge.foundation.epistemic_state.transition import EpistemicTransition
from knowledge.foundation.epistemic_state.policy import EpistemicPolicy

class EpistemicValidator:
    """Validates epistemic state transitions and policies."""
    def __init__(self, policy: Optional[EpistemicPolicy] = None):
        self.policy = policy or EpistemicPolicy()

    def validate_transition(self, state: EpistemicState, new_status: EpistemicState,
                            evidence_present: bool = False) -> tuple[bool, str]:
        """Validate if a transition is allowed under the current policy."""
        # 1. Structural transition check
        if not EpistemicTransition.can_transition(state, new_status):
            return False, f"Invalid transition: {state} → {new_status}"

        # 2. Evidence requirement
        if self.policy.require_evidence and not evidence_present:
            return False, f"Evidence required for transition to {new_status}"

        # 3. Human review requirement (uses value string)
        if self.policy.requires_human(new_status.value):
            return False, f"Human review required for {new_status}"

        return True, "Valid transition"

    # The following methods expect an entity (or any object) with:
    #   - epistemic_state (EpistemicState)
    #   - updated_at (datetime)
    def check_decay(self, entity: Any, current_time: datetime) -> bool:
        """Check if the entity's epistemic state has decayed (needs review)."""
        if entity.epistemic_state in (EpistemicState.INVALIDATED,):
            return False
        age_days = (current_time - entity.updated_at).days
        return age_days > self.policy.review_interval_days

    def requires_review(self, entity: Any, current_time: datetime) -> bool:
        """Check if the entity requires review."""
        if entity.epistemic_state == EpistemicState.UNKNOWN:
            return False
        return self.check_decay(entity, current_time)
