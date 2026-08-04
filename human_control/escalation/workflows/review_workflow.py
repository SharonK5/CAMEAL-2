"""
CAMEAL Human Review Workflow

Handles expert review of escalated items.

Used for:
- Low confidence outputs
- Evidence quality concerns
- Context completeness issues
- Moderate risk assessments

Does NOT:
- Trigger escalation
- Assign reviewers
- Resolve conflicts requiring adjudication
"""

from typing import Dict, Any

from .base_workflow import (
    BaseWorkflow,
    WorkflowResult
)


class ReviewWorkflow(BaseWorkflow):
    """
    Standard human review workflow.
    """


    @property
    def name(self) -> str:
        return "review_workflow"


    @property
    def description(self) -> str:
        return (
            "Allows a qualified reviewer to examine "
            "escalated evidence, context, or AI outputs "
            "and provide a decision."
        )


    @property
    def workflow_type(self) -> str:
        return "review"


    def execute(
        self,
        escalation: Dict[str, Any]
    ) -> WorkflowResult:
        """
        Execute review process.

        Actual human interaction occurs through
        HITL interfaces. This workflow manages
        the lifecycle and records the outcome.
        """

        if not self.validate_input(escalation):

            return WorkflowResult(

                workflow_name=self.name,

                status="failed",

                reason=(
                    "Invalid escalation payload"
                ),

                audit_entries=[
                    self.create_audit_entry(
                        action="review_failed",
                        details={
                            "reason":
                            "missing_required_fields"
                        }
                    )
                ]
            )


        review_context = self._prepare_review_context(
            escalation
        )


        return WorkflowResult(

            workflow_name=self.name,

            status="pending_review",

            metadata={
                "review_context": review_context
            },

            audit_entries=[
                self.create_audit_entry(
                    action="review_initiated",
                    details={
                        "severity":
                            escalation.get(
                                "severity"
                            )
                    }
                )
            ]
        )


    def complete_review(
        self,
        escalation_id: str,
        reviewer_id: str,
        decision: str,
        justification: str
    ) -> WorkflowResult:
        """
        Complete a human review decision.

        Decisions:
        - approve
        - reject
        - request_information
        - escalate
        """

        valid_decisions = [
            "approve",
            "reject",
            "request_information",
            "escalate"
        ]


        if decision not in valid_decisions:

            return WorkflowResult(

                workflow_name=self.name,

                status="failed",

                reason=(
                    "Invalid review decision"
                )
            )


        return WorkflowResult(

            workflow_name=self.name,

            status="completed",

            decision=decision,

            reason=justification,

            completed_by=reviewer_id,

            metadata={
                "escalation_id": escalation_id
            },

            audit_entries=[
                self.create_audit_entry(
                    action="review_completed",
                    actor=reviewer_id,
                    details={
                        "decision": decision
                    }
                )
            ]
        )


    def _prepare_review_context(
        self,
        escalation: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        Prepare information presented to reviewer.
        """

        return {

            "escalation_id":
                escalation.get(
                    "escalation_id"
                ),

            "reason":
                escalation.get(
                    "reason"
                ),

            "severity":
                escalation.get(
                    "severity"
                ),

            "domain":
                escalation.get(
                    "domain"
                ),

            "evidence":
                escalation.get(
                    "evidence",
                    []
                ),

            "context":
                escalation.get(
                    "context",
                    {}
                )
        }
