"""
CAMEAL Adjudication Workflow

Handles structured resolution of conflicting evidence,
expert opinions, model outputs, and governance decisions.

Responsibilities:
- Collect competing positions
- Evaluate supporting evidence
- Record adjudication decision
- Preserve rationale and accountability

Does NOT:
- Detect conflicts
- Assign adjudicators
- Calculate evidence quality
- Override governance policies
"""

from typing import Dict, Any, List

from .base_workflow import (
    BaseWorkflow,
    WorkflowResult
)


class AdjudicationWorkflow(BaseWorkflow):
    """
    Multi-party decision resolution workflow.
    """

    @property
    def name(self) -> str:
        return "adjudication_workflow"


    @property
    def description(self) -> str:
        return (
            "Resolves conflicting evidence, "
            "expert opinions, or system outputs "
            "through structured human adjudication."
        )


    @property
    def workflow_type(self) -> str:
        return "adjudication"


    def execute(
        self,
        escalation: Dict[str, Any]
    ) -> WorkflowResult:
        """
        Execute adjudication process.

        Expected escalation payload:

        {
            "escalation_id": "...",
            "reason": "...",
            "conflicts": [],
            "participants": []
        }
        """

        if not self.validate_input(escalation):

            return WorkflowResult(

                workflow_name=self.name,

                status="failed",

                decision="rejected",

                reason=(
                    "Invalid escalation payload"
                ),

                audit_entries=[
                    self.create_audit_entry(
                        action="validation_failed"
                    )
                ]
            )


        conflicts = escalation.get(
            "conflicts",
            []
        )


        if not conflicts:

            return WorkflowResult(

                workflow_name=self.name,

                status="completed",

                decision="no_action",

                reason=(
                    "No conflicting positions found"
                ),

                audit_entries=[
                    self.create_audit_entry(
                        action="no_conflict"
                    )
                ]
            )


        return self._create_pending_adjudication(
            escalation
        )


    def _create_pending_adjudication(
        self,
        escalation: Dict[str, Any]
    ) -> WorkflowResult:
        """
        Creates adjudication case.

        Final determination happens after
        authorized human review.
        """

        audit = self.create_audit_entry(

            action="adjudication_started",

            details={

                "conflict_count":
                    len(
                        escalation.get(
                            "conflicts",
                            []
                        )
                    ),

                "escalation_id":
                    escalation.get(
                        "escalation_id"
                    )
            }
        )


        return WorkflowResult(

            workflow_name=self.name,

            status="pending_review",

            decision=None,

            reason=(
                "Awaiting adjudicator determination"
            ),

            metadata={

                "requires":

                    [
                        "domain_expert_review",
                        "evidence_comparison",
                        "decision_rationale"
                    ]
            },

            audit_entries=[
                audit
            ]
        )


    def submit_decision(
        self,
        adjudicator: str,
        decision: str,
        rationale: str,
        evidence_used: List[str]
    ) -> WorkflowResult:
        """
        Records final adjudication decision.

        Possible decisions:

        - accept_position_a
        - accept_position_b
        - merge_positions
        - request_more_evidence
        - unresolved
        """

        return WorkflowResult(

            workflow_name=self.name,

            status="completed",

            decision=decision,

            reason=rationale,

            completed_by=adjudicator,

            metadata={

                "evidence_used":
                    evidence_used

            },

            audit_entries=[

                self.create_audit_entry(

                    action="adjudication_completed",

                    actor=adjudicator,

                    details={

                        "decision":
                            decision

                    }
                )
            ]
        )
