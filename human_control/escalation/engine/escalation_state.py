"""
CAMEAL Escalation State Model

Defines the lifecycle of an escalation case and validates
state transitions.

Responsibilities:
- Define escalation states
- Define valid transitions
- Identify terminal states
- Validate state changes

Does NOT:
- Execute workflows
- Assign reviewers
- Evaluate escalation rules
"""

from enum import Enum
from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Optional


class EscalationState(str, Enum):
    """Lifecycle states for an escalation."""

    DETECTED = "detected"
    EVALUATING = "evaluating"
    ESCALATED = "escalated"
    QUEUED = "queued"
    ASSIGNED = "assigned"
    UNDER_REVIEW = "under_review"
    WAITING_FOR_INFORMATION = "waiting_for_information"
    APPROVED = "approved"
    REJECTED = "rejected"
    OVERRIDDEN = "overridden"
    RESOLVED = "resolved"
    CLOSED = "closed"
    CANCELLED = "cancelled"


VALID_TRANSITIONS = {

    EscalationState.DETECTED: {
        EscalationState.EVALUATING,
        EscalationState.CANCELLED,
    },

    EscalationState.EVALUATING: {
        EscalationState.ESCALATED,
        EscalationState.CLOSED,
    },

    EscalationState.ESCALATED: {
        EscalationState.QUEUED,
        EscalationState.CANCELLED,
    },

    EscalationState.QUEUED: {
        EscalationState.ASSIGNED,
    },

    EscalationState.ASSIGNED: {
        EscalationState.UNDER_REVIEW,
        EscalationState.CANCELLED,
    },

    EscalationState.UNDER_REVIEW: {
        EscalationState.WAITING_FOR_INFORMATION,
        EscalationState.APPROVED,
        EscalationState.REJECTED,
        EscalationState.OVERRIDDEN,
    },

    EscalationState.WAITING_FOR_INFORMATION: {
        EscalationState.UNDER_REVIEW,
        EscalationState.CANCELLED,
    },

    EscalationState.APPROVED: {
        EscalationState.RESOLVED,
    },

    EscalationState.REJECTED: {
        EscalationState.RESOLVED,
    },

    EscalationState.OVERRIDDEN: {
        EscalationState.RESOLVED,
    },

    EscalationState.RESOLVED: {
        EscalationState.CLOSED,
    },

    EscalationState.CLOSED: set(),

    EscalationState.CANCELLED: set(),
}


TERMINAL_STATES = {

    EscalationState.CLOSED,
    EscalationState.CANCELLED,

}


@dataclass
class EscalationStatus:

    escalation_id: str

    state: EscalationState

    previous_state: Optional[EscalationState] = None

    updated_at: datetime = datetime.now(timezone.utc)

    updated_by: Optional[str] = None


class EscalationStateManager:
    """
    Validates escalation lifecycle transitions.
    """

    @staticmethod
    def can_transition(
        current: EscalationState,
        target: EscalationState,
    ) -> bool:

        return target in VALID_TRANSITIONS.get(current, set())


    @staticmethod
    def transition(
        status: EscalationStatus,
        target: EscalationState,
        updated_by: str = "system",
    ) -> EscalationStatus:

        if not EscalationStateManager.can_transition(
            status.state,
            target,
        ):
            raise ValueError(
                f"Invalid escalation transition: "
                f"{status.state.value} -> {target.value}"
            )

        return EscalationStatus(
            escalation_id=status.escalation_id,
            previous_state=status.state,
            state=target,
            updated_at=datetime.now(timezone.utc),
            updated_by=updated_by,
        )


    @staticmethod
    def is_terminal(
        state: EscalationState,
    ) -> bool:

        return state in TERMINAL_STATES
