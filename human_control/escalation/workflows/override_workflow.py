"""
CAMEAL Override Workflow

Handles authorized human overrides of AI/system decisions.

The workflow ensures:
- authority validation
- justification capture
- evidence linkage
- audit traceability
- learning feedback generation

"""

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Dict, Any, List


@dataclass
class OverrideRequest:
    """
    Represents a human override request.
    """

    escalation_id: str

    requester_id: str

    original_decision: Dict[str, Any]

    override_decision: Dict[str, Any]

    justification: str

    evidence_references: List[str]

    authority_level: str



@dataclass
class OverrideResult:
    """
    Result of override workflow execution.
    """

    approved: bool

    status: str

    reason: str

    audit_record: Dict[str, Any]



class OverrideWorkflow:
    """
    Executes controlled override workflow.
    """


    name = "override_workflow"


    REQUIRED_FIELDS = [
        "escalation_id",
        "requester_id",
        "justification",
        "evidence_references",
        "authority_level"
    ]


    def execute(
        self,
        request: OverrideRequest
    ) -> OverrideResult:


        validation = self._validate_request(
            request
        )


        if not validation["valid"]:

            return OverrideResult(
                approved=False,
                status="rejected",
                reason=validation["reason"],
                audit_record={}
            )


        audit_record = self._create_audit_record(
            request
        )


        return OverrideResult(
            approved=True,
            status="override_approved",
            reason="Authorized override completed",
            audit_record=audit_record
        )


    def _validate_request(
        self,
        request: OverrideRequest
    ) -> Dict[str, Any]:


        missing = []


        for field in self.REQUIRED_FIELDS:

            value = getattr(
                request,
                field,
                None
            )

            if not value:

                missing.append(field)


        if missing:

            return {
                "valid": False,
                "reason": (
                    f"Missing required fields: {missing}"
                )
            }


        if not request.evidence_references:

            return {
                "valid": False,
                "reason":
                    "Override requires supporting evidence"
            }


        return {
            "valid": True
        }


    def _create_audit_record(
        self,
        request: OverrideRequest
    ) -> Dict[str, Any]:

        return {

            "event_type":
                "human_override",

            "escalation_id":
                request.escalation_id,

            "requester_id":
                request.requester_id,

            "authority_level":
                request.authority_level,

            "original_decision":
                request.original_decision,

            "override_decision":
                request.override_decision,

            "justification":
                request.justification,

            "evidence_references":
                request.evidence_references,

            "timestamp":
                datetime.now(
                    timezone.utc
                ).isoformat(),

            "learning_signal":
                True
        }
