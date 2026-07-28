"""
Epistemic transitions.

Defines allowed movement between knowledge maturity states.
Actual transition authorization is handled by validators.
"""

from typing import Set, Dict

from .epistemic_state import EpistemicState


class EpistemicTransition:
    """
    Structural epistemic transition graph.

    This defines possibility, not permission.
    Permission requires evidence validation.
    """


    ALLOWED: Dict[
        EpistemicState,
        Set[EpistemicState]
    ] = {


        EpistemicState.UNKNOWN:
            {
                EpistemicState.HYPOTHESIS,
                EpistemicState.INVALIDATED,
            },


        EpistemicState.HYPOTHESIS:
            {
                EpistemicState.SUPPORTED,
                EpistemicState.INVALIDATED,
            },


        EpistemicState.SUPPORTED:
            {
                EpistemicState.VERIFIED,
                EpistemicState.INVALIDATED,
            },


        EpistemicState.VERIFIED:
            {
                EpistemicState.ESTABLISHED,
                EpistemicState.INVALIDATED,
            },


        EpistemicState.ESTABLISHED:
            {
                EpistemicState.INVALIDATED,
            },


        EpistemicState.INVALIDATED:
            set(),
    }



    @classmethod
    def can_transition(
        cls,
        from_state: EpistemicState,
        to_state: EpistemicState
    ) -> bool:

        return (
            to_state
            in cls.ALLOWED.get(
                from_state,
                set()
            )
        )



    @classmethod
    def get_next_states(
        cls,
        state: EpistemicState
    ) -> Set[EpistemicState]:

        return cls.ALLOWED.get(
            state,
            set()
        ).copy()



    @classmethod
    def is_terminal(
        cls,
        state: EpistemicState
    ) -> bool:

        return not bool(
            cls.get_next_states(state)
        )
