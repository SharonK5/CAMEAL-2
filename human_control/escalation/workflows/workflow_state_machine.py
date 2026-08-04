"""
CAMEAL Workflow State Machine

Controls lifecycle transitions for human
intervention workflows.

Responsibilities:
- Maintain workflow state
- Validate transitions
- Record state changes
- Prevent invalid lifecycle movement

Does NOT:
- Execute workflows
- Assign users
- Make decisions
"""


from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Dict, List, Optional


@dataclass
class StateTransition:
    """
    Records a workflow state change.
    """

    from_state: str

    to_state: str

    actor: Optional[str]

    reason: Optional[str]

    timestamp: str = field(
        default_factory=lambda:
        datetime.now(timezone.utc).isoformat()
    )


class WorkflowStateMachine:
    """
    Controls valid workflow lifecycle transitions.
    """


    STATES = {

        "CREATED",

        "TRIAGED",

        "ASSIGNED",

        "UNDER_REVIEW",

        "DECISION_PENDING",

        "APPROVED",

        "REJECTED",

        "OVERRIDDEN",

        "CLOSED",

        "LEARNED"

    }


    TRANSITIONS = {


        "CREATED": [

            "TRIAGED"

        ],


        "TRIAGED": [

            "ASSIGNED",

            "CLOSED"

        ],


        "ASSIGNED": [

            "UNDER_REVIEW"

        ],


        "UNDER_REVIEW": [

            "DECISION_PENDING",

            "CLOSED"

        ],


        "DECISION_PENDING": [

            "APPROVED",

            "REJECTED",

            "OVERRIDDEN"

        ],


        "APPROVED": [

            "CLOSED",

            "LEARNED"

        ],


        "REJECTED": [

            "CLOSED",

            "LEARNED"

        ],


        "OVERRIDDEN": [

            "CLOSED",

            "LEARNED"

        ],


        "CLOSED": [

            "LEARNED"

        ],


        "LEARNED": []

    }


    def __init__(
        self,
        initial_state: str = "CREATED"
    ):

        self.current_state = initial_state

        self.history: List[
            StateTransition
        ] = []


        self._validate_state(
            initial_state
        )


    def transition(
        self,
        new_state: str,
        actor: Optional[str] = None,
        reason: Optional[str] = None
    ) -> bool:
        """
        Move workflow to a new state.
        """

        self._validate_state(
            new_state
        )


        allowed = self.TRANSITIONS.get(
            self.current_state,
            []
        )


        if new_state not in allowed:

            raise ValueError(
                f"Invalid transition: "
                f"{self.current_state} -> {new_state}"
            )


        transition = StateTransition(

            from_state=self.current_state,

            to_state=new_state,

            actor=actor,

            reason=reason

        )


        self.history.append(
            transition
        )


        self.current_state = new_state


        return True


    def can_transition(
        self,
        new_state: str
    ) -> bool:
        """
        Check whether transition is valid.
        """

        return (
            new_state in
            self.TRANSITIONS.get(
                self.current_state,
                []
            )
        )


    def get_history(
        self
    ) -> List[StateTransition]:

        return self.history


    def _validate_state(
        self,
        state: str
    ):

        if state not in self.STATES:

            raise ValueError(
                f"Unknown workflow state: {state}"
            )
