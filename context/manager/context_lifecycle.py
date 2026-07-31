"""
Context Lifecycle – manages state transitions.
"""

from typing import Optional
from .policies.lifecycle_policy import ContextLifecycleState, LifecyclePolicy


class ContextLifecycle:
    def __init__(self, initial_state: ContextLifecycleState = ContextLifecycleState.NEW):
        self._state = initial_state

    @property
    def state(self) -> ContextLifecycleState:
        return self._state

    def transition_to(self, new_state: ContextLifecycleState) -> bool:
        if LifecyclePolicy.can_transition(self._state, new_state):
            self._state = new_state
            return True
        return False

    def can_transition_to(self, new_state: ContextLifecycleState) -> bool:
        return LifecyclePolicy.can_transition(self._state, new_state)
