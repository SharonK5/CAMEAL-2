"""
Lifecycle Policy – defines allowed state transitions.
"""

from enum import Enum
from typing import Set, Dict, Optional


class ContextLifecycleState(Enum):
    NEW = "NEW"
    EXTRACTED = "EXTRACTED"
    ENRICHED = "ENRICHED"
    VALIDATED = "VALIDATED"
    APPROVED = "APPROVED"
    PERSISTED = "PERSISTED"
    ARCHIVED = "ARCHIVED"
    REJECTED = "REJECTED"


class LifecyclePolicy:
    # Define allowed transitions: from_state -> set of allowed to_states
    _transitions: Dict[ContextLifecycleState, Set[ContextLifecycleState]] = {
        ContextLifecycleState.NEW: {ContextLifecycleState.EXTRACTED, ContextLifecycleState.REJECTED},
        ContextLifecycleState.EXTRACTED: {ContextLifecycleState.ENRICHED, ContextLifecycleState.REJECTED},
        ContextLifecycleState.ENRICHED: {ContextLifecycleState.VALIDATED, ContextLifecycleState.REJECTED},
        ContextLifecycleState.VALIDATED: {ContextLifecycleState.APPROVED, ContextLifecycleState.REJECTED},
        ContextLifecycleState.APPROVED: {ContextLifecycleState.PERSISTED, ContextLifecycleState.ARCHIVED},
        ContextLifecycleState.PERSISTED: {ContextLifecycleState.ARCHIVED},
        ContextLifecycleState.ARCHIVED: set(),
        ContextLifecycleState.REJECTED: set(),
    }

    @classmethod
    def can_transition(cls, from_state: ContextLifecycleState, to_state: ContextLifecycleState) -> bool:
        allowed = cls._transitions.get(from_state, set())
        return to_state in allowed

    @classmethod
    def get_allowed_next_states(cls, from_state: ContextLifecycleState) -> Set[ContextLifecycleState]:
        return cls._transitions.get(from_state, set())
