"""
Governance API

External governance interface.
"""

from ..governance.governance_engine import GovernanceEngine
from ..models.decision import Decision


class GovernanceAPI:
    """
    Public governance boundary.

    Encapsulates:
    - policy evaluation
    - constitutional enforcement
    - HITL/HOTL routing
    """

    def __init__(
        self,
        governance_engine: GovernanceEngine,
    ):
        self._engine = governance_engine


    def evaluate(
        self,
        context,
    ) -> Decision:
        """
        Evaluate governance state.
        """

        return self._engine.evaluate(context)


    def approve(
        self,
        decision_id: str,
    ):
        """
        Approve governed decision.
        """

        return self._engine.approve(decision_id)


    def reject(
        self,
        decision_id: str,
        reason: str,
    ):
        """
        Reject governed decision.
        """

        return self._engine.reject(
            decision_id,
            reason,
        )
