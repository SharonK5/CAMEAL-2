"""
CAMEAL Foundation Lifecycle State Machine

Responsible for:
- governed state transitions
- transition validation
- lifecycle events
- audit hooks
- invariant enforcement
"""

from dataclasses import dataclass, field
from enum import Enum
from datetime import datetime, timezone
from typing import Dict, Set, List, Callable, Optional, Any


# ============================================================
# STATES
# ============================================================

class LifecycleState(str, Enum):

    DRAFT = "DRAFT"
    REVIEW = "REVIEW"
    APPROVED = "APPROVED"
    ACTIVE = "ACTIVE"
    ARCHIVED = "ARCHIVED"
    DEPRECATED = "DEPRECATED"


# ============================================================
# TRANSITION EVENT
# ============================================================

@dataclass(frozen=True)
class LifecycleEvent:

    entity_id: str
    from_state: LifecycleState
    to_state: LifecycleState

    actor: str
    reason: Optional[str]

    timestamp: datetime = field(
        default_factory=lambda: datetime.now(timezone.utc)
    )


# ============================================================
# TRANSITION RULES
# ============================================================

class LifecycleTransition:

    """
    Constitutional lifecycle rules.

    These should eventually load from:
    constitution/lifecycle_rules.yaml
    """

    RULES: Dict[
        LifecycleState,
        Set[LifecycleState]
    ] = {

        LifecycleState.DRAFT:
            {
                LifecycleState.REVIEW
            },

        LifecycleState.REVIEW:
            {
                LifecycleState.APPROVED,
                LifecycleState.DRAFT
            },

        LifecycleState.APPROVED:
            {
                LifecycleState.ACTIVE
            },

        LifecycleState.ACTIVE:
            {
                LifecycleState.ARCHIVED,
                LifecycleState.DEPRECATED
            },

        LifecycleState.ARCHIVED:
            set(),

        LifecycleState.DEPRECATED:
            set(),
    }


    @classmethod
    def can_transition(
        cls,
        current: LifecycleState,
        target: LifecycleState
    ) -> bool:

        return target in cls.RULES.get(
            current,
            set()
        )


    @classmethod
    def available(
        cls,
        current: LifecycleState
    ) -> Set[LifecycleState]:

        return cls.RULES.get(
            current,
            set()
        ).copy()


# ============================================================
# STATE MACHINE
# ============================================================

class LifecycleStateMachine:


    def __init__(
        self,
        entity_id: str,
        initial_state: LifecycleState = LifecycleState.DRAFT,
        event_handler: Optional[
            Callable[[LifecycleEvent], None]
        ] = None
    ):

        self.entity_id = entity_id

        self._state = initial_state

        self.history: List[LifecycleEvent] = []

        self.event_handler = event_handler



    @property
    def state(self):

        return self._state



    def transition_to(
        self,
        new_state: LifecycleState,
        actor: str,
        reason: Optional[str] = None
    ):

        old_state = self._state


        if not LifecycleTransition.can_transition(
            old_state,
            new_state
        ):

            raise ValueError(
                f"""
                Invalid lifecycle transition:
                {old_state.value}
                →
                {new_state.value}
                """
            )


        event = LifecycleEvent(

            entity_id=self.entity_id,

            from_state=old_state,

            to_state=new_state,

            actor=actor,

            reason=reason
        )


        self._state = new_state


        self.history.append(event)


        if self.event_handler:

            self.event_handler(event)



    def can_move_to(
        self,
        target: LifecycleState
    ) -> bool:

        return LifecycleTransition.can_transition(
            self._state,
            target
        )


    def next_states(self):

        return LifecycleTransition.available(
            self._state
        )


    def is_terminal(self):

        return len(
            self.next_states()
        ) == 0



    def audit_log(self):

        return list(self.history)



    def __repr__(self):

        return (
            f"LifecycleStateMachine("
            f"entity={self.entity_id}, "
            f"state={self._state.value})"
        )
