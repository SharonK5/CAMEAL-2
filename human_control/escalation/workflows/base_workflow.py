"""
CAMEAL Human Control Workflow Foundation

Provides the abstract interface for all escalation workflows.

Implemented by:
    - ReviewWorkflow
    - ApprovalWorkflow
    - AdjudicationWorkflow
    - OverrideWorkflow
    - ClosureWorkflow

Responsibilities:
    - Define workflow contract
    - Standardize execution results
    - Provide audit helpers

Does NOT:
    - Detect escalation conditions
    - Assign human reviewers
    - Apply escalation policies
    - Resolve decisions
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional
from uuid import uuid4


# =============================================================================
# Workflow Result
# =============================================================================

@dataclass
class WorkflowResult:
    """
    Standard result returned by every workflow.
    """

    workflow_id: str

    workflow_name: str

    status: str

    decision: Optional[str] = None

    reason: Optional[str] = None

    actor: Optional[str] = None

    metadata: Dict[str, Any] = field(
        default_factory=dict
    )

    audit_trail: List[Dict[str, Any]] = field(
        default_factory=list
    )

    created_at: str = field(
        default_factory=lambda:
        datetime.now(timezone.utc).isoformat()
    )


# =============================================================================
# Base Workflow
# =============================================================================

class BaseWorkflow(ABC):
    """
    Abstract workflow definition.

    All CAMEAL human intervention workflows
    must implement this contract.
    """

    def __init__(self):

        self.workflow_id = str(
            uuid4()
        )

        self.created_at = datetime.now(
            timezone.utc
        )


    # -------------------------------------------------------------------------
    # Workflow Metadata
    # -------------------------------------------------------------------------

    @property
    @abstractmethod
    def name(self) -> str:
        """
        Unique workflow identifier.
        """
        pass


    @property
    def description(self) -> str:
        """
        Human-readable workflow description.
        """
        return ""


    @property
    def category(self) -> str:
        """
        Workflow classification.

        Examples:
            review
            approval
            adjudication
            override
            closure
        """
        return "general"


    # -------------------------------------------------------------------------
    # Execution Contract
    # -------------------------------------------------------------------------

    @abstractmethod
    def execute(
        self,
        context: Dict[str, Any]
    ) -> WorkflowResult:
        """
        Execute workflow.

        Parameters:
            context:
                Escalation context containing:
                - escalation_id
                - trigger
                - severity
                - evidence
                - metadata

        Returns:
            WorkflowResult
        """
        pass


    # -------------------------------------------------------------------------
    # Validation
    # -------------------------------------------------------------------------

    def validate(
        self,
        context: Dict[str, Any]
    ) -> bool:
        """
        Basic workflow input validation.

        Child workflows may extend.
        """

        required = [
            "escalation_id",
            "severity",
            "reason"
        ]

        return all(
            key in context
            for key in required
        )


    # -------------------------------------------------------------------------
    # Audit Support
    # -------------------------------------------------------------------------

    def audit_entry(
        self,
        action: str,
        actor: Optional[str] = None,
        details: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """
        Create standardized audit event.
        """

        return {
            "workflow_id": self.workflow_id,
            "workflow": self.name,
            "action": action,
            "actor": actor,
            "details": details or {},
            "timestamp":
                datetime.now(
                    timezone.utc
                ).isoformat()
        }


    # -------------------------------------------------------------------------
    # Result Builder
    # -------------------------------------------------------------------------

    def result(
        self,
        status: str,
        decision: Optional[str] = None,
        reason: Optional[str] = None,
        actor: Optional[str] = None,
        metadata: Optional[Dict[str, Any]] = None
    ) -> WorkflowResult:
        """
        Convenience method for child workflows.
        """

        return WorkflowResult(

            workflow_id=self.workflow_id,

            workflow_name=self.name,

            status=status,

            decision=decision,

            reason=reason,

            actor=actor,

            metadata=metadata or {},

            audit_trail=[
                self.audit_entry(
                    action=status,
                    actor=actor
                )
            ]
        )
