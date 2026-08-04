"""
CAMEAL Escalation Engine

Responsible for converting system signals into
governed human intervention decisions.

Pipeline:

Event
  |
  v
Rule Evaluation
  |
  v
Severity Assessment
  |
  v
Priority Assignment
  |
  v
State Management
  |
  v
Explanation + Decision Trace

"""

from datetime import datetime, timezone
from uuid import uuid4

from .rule_evaluator import RuleEvaluator
from .severity_calculator import SeverityCalculator
from .priority_manager import PriorityManager
from .escalation_state import EscalationState
from .explanation_builder import ExplanationBuilder


class EscalationEngine:
    """
    Main escalation decision processor.
    """


    def __init__(
        self,
        rules=None
    ):

        self.rule_evaluator = RuleEvaluator()

        self.severity_calculator = (
            SeverityCalculator()
        )

        self.priority_manager = (
            PriorityManager()
        )

        self.explanation_builder = (
            ExplanationBuilder()
        )

        self.rules = rules or {}


    def evaluate(
        self,
        event: dict
    ) -> dict:
        """
        Evaluate whether an event requires escalation.

        Parameters:
            event:
                System event containing signals
                such as confidence, risk, quality,
                conflicts, domain, context.

        Returns:
            Escalation decision object.
        """


        escalation_id = (
            self._generate_id()
        )


        # -------------------------------------------------
        # 1. Evaluate escalation rules
        # -------------------------------------------------

        triggered_rules = (
            self.rule_evaluator.evaluate(
                event,
                self.rules
            )
        )


        # -------------------------------------------------
        # 2. Calculate severity
        # -------------------------------------------------

        severity = (
            self.severity_calculator.calculate(

                risk_score=event.get(
                    "risk_score",
                    0
                ),

                confidence=event.get(
                    "confidence",
                    1
                ),

                conflict_score=event.get(
                    "conflict_score",
                    0
                )

            )
        )


        # -------------------------------------------------
        # 3. Assign priority
        # -------------------------------------------------

        priority = (
            self.priority_manager.calculate(
                severity
            )
        )


        # -------------------------------------------------
        # 4. Determine escalation state
        # -------------------------------------------------

        should_escalate = (
            bool(triggered_rules)
            or severity in [
                "high",
                "critical"
            ]
        )


        state = (

            EscalationState.ESCALATED

            if should_escalate

            else EscalationState.CLOSED

        )


        # -------------------------------------------------
        # 5. Build preliminary result
        # -------------------------------------------------

        result = {

            "escalation_id":
                escalation_id,


            "timestamp":
                datetime.now(
                    timezone.utc
                ).isoformat(),


            "state":
                state.value,


            "severity":
                severity,


            "priority":
                priority,


            "triggered_rules":
                triggered_rules,


            "event_reference":
                event.get(
                    "event_id"
                )

        }


        # -------------------------------------------------
        # 6. Generate explanation
        # -------------------------------------------------

        explanation = (
            self.explanation_builder.build(

                result,

                event,

                self.rules

            )
        )


        result[
            "explanation"
        ] = explanation


        return result



    def update_state(
        self,
        escalation: dict,
        new_state: EscalationState
    ) -> dict:
        """
        Update escalation lifecycle state.
        """

        escalation[
            "state"
        ] = new_state.value


        escalation[
            "updated_at"
        ] = datetime.now(
            timezone.utc
        ).isoformat()


        return escalation



    def _generate_id(
        self
    ) -> str:

        return (
            f"ESC-{uuid4().hex[:12]}"
        )
