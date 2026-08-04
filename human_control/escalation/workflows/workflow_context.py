"""
CAMEAL Workflow Context

Shared context object passed through human intervention workflows.

Responsibilities:
- Store escalation case information
- Carry evidence references
- Maintain actors and decisions
- Support auditability

Does NOT:
- Evaluate triggers
- Calculate risk/confidence
- Execute workflows
"""

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Dict, Any, List, Optional


@dataclass
class WorkflowContext:
    """
    Runtime context for an escalation workflow.
    """

    escalation_id: str

    workflow_type: str

    severity: str

    reason: str


    # Context dimensions
    domain: Optional[str] = None

    jurisdiction: Optional[str] = None

    institution: Optional[str] = None


    # Source information
    evidence_refs: List[str] = field(
        default_factory=list
    )

    source_refs: List[str] = field(
        default_factory=list
    )


    # Scores at escalation time
    confidence_score: Optional[float] = None

    risk_score: Optional[float] = None

    quality_score: Optional[float] = None


    # Human actors
    assigned_to: List[str] = field(
        default_factory=list
    )

    reviewers: List[str] = field(
        default_factory=list
    )

    approvers: List[str] = field(
        default_factory=list
    )


    # Workflow execution
    state: str = "CREATED"

    decision: Optional[str] = None

    decision_reason: Optional[str] = None


    # Extensible metadata
    metadata: Dict[str, Any] = field(
        default_factory=dict
    )


    # Audit trail
    history: List[Dict[str, Any]] = field(
        default_factory=list
    )


    created_at: str = field(
        default_factory=lambda:
        datetime.now(
            timezone.utc
        ).isoformat()
    )


    updated_at: str = field(
        default_factory=lambda:
        datetime.now(
            timezone.utc
        ).isoformat()
    )


    def update_state(
        self,
        new_state: str,
        actor: Optional[str] = None
    ):
        """
        Update workflow state and record transition.
        """

        self.history.append(
            {
                "event": "state_change",
                "from": self.state,
                "to": new_state,
                "actor": actor,
                "timestamp":
                    datetime.now(
                        timezone.utc
                    ).isoformat()
            }
        )

        self.state = new_state

        self.updated_at = (
            datetime.now(
                timezone.utc
            ).isoformat()
        )


    def add_decision(
        self,
        decision: str,
        reason: str,
        actor: str
    ):
        """
        Record human decision.
        """

        self.decision = decision

        self.decision_reason = reason

        self.history.append(
            {
                "event": "decision",
                "decision": decision,
                "reason": reason,
                "actor": actor,
                "timestamp":
                    datetime.now(
                        timezone.utc
                    ).isoformat()
            }
        )


    def add_actor(
        self,
        actor_id: str,
        role: str
    ):
        """
        Register workflow participant.
        """

        if role == "reviewer":
            self.reviewers.append(actor_id)

        elif role == "approver":
            self.approvers.append(actor_id)

        else:
            self.assigned_to.append(actor_id)


    def add_metadata(
        self,
        key: str,
        value: Any
    ):
        """
        Add additional workflow data.
        """

        self.metadata[key] = value


    def to_dict(self) -> Dict[str, Any]:
        """
        Serialize workflow context.
        """

        return {

            "escalation_id":
                self.escalation_id,

            "workflow_type":
                self.workflow_type,

            "severity":
                self.severity,

            "reason":
                self.reason,

            "domain":
                self.domain,

            "jurisdiction":
                self.jurisdiction,

            "institution":
                self.institution,

            "evidence_refs":
                self.evidence_refs,

            "confidence_score":
                self.confidence_score,

            "risk_score":
                self.risk_score,

            "quality_score":
                self.quality_score,

            "state":
                self.state,

            "decision":
                self.decision,

            "history":
                self.history,

            "metadata":
                self.metadata
        }
