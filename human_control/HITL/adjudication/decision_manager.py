"""
CAMEAL HITL Decision Manager

Responsible for managing human adjudication decisions.

The Decision Manager does not determine outcomes.
It controls:
- decision lifecycle
- authority checks
- rationale capture
- evidence linkage
- audit metadata
"""


from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Dict, List, Optional
from uuid import uuid4


class InvalidDecisionState(Exception):
    pass


class UnauthorizedDecision(Exception):
    pass


@dataclass
class Decision:

    decision_id: str

    case_id: str

    status: str

    decision_type: str

    decision_value: Optional[str]

    authority: Optional[str]

    reviewer_id: Optional[str]

    rationale: Optional[str]

    evidence_refs: List[str]

    alternatives_considered: List[str]

    created_at: str

    updated_at: str

    metadata: Dict = field(default_factory=dict)



class DecisionManager:
    """
    Controls HITL decision lifecycle.
    """

    VALID_STATES = {

        "DRAFT": [
            "SUBMITTED"
        ],

        "SUBMITTED": [
            "UNDER_REVIEW",
            "ESCALATED"
        ],

        "UNDER_REVIEW": [
            "APPROVED",
            "REJECTED",
            "ESCALATED"
        ],

        "APPROVED": [
            "PUBLISHED",
            "ARCHIVED"
        ],

        "REJECTED": [
            "ARCHIVED"
        ],

        "ESCALATED": [
            "UNDER_REVIEW"
        ],

        "PUBLISHED": [
            "ARCHIVED"
        ]
    }


    def __init__(
        self,
        authority_validator=None,
        audit_logger=None
    ):

        self.authority_validator = (
            authority_validator
        )

        self.audit_logger = audit_logger

        self.decisions = {}



    def create_decision(
        self,
        case_id: str,
        decision_type: str,
        evidence_refs: List[str]
    ) -> Decision:

        now = self._timestamp()

        decision = Decision(

            decision_id=str(uuid4()),

            case_id=case_id,

            status="DRAFT",

            decision_type=decision_type,

            decision_value=None,

            authority=None,

            reviewer_id=None,

            rationale=None,

            evidence_refs=evidence_refs,

            alternatives_considered=[],

            created_at=now,

            updated_at=now
        )


        self.decisions[
            decision.decision_id
        ] = decision


        return decision



    def assign_reviewer(
        self,
        decision_id: str,
        reviewer_id: str,
        authority: str
    ):

        decision = self._get(decision_id)


        if self.authority_validator:

            authorized = (
                self.authority_validator
                .validate(
                    reviewer_id,
                    authority,
                    decision.decision_type
                )
            )

            if not authorized:
                raise UnauthorizedDecision(
                    "Reviewer lacks decision authority"
                )


        decision.reviewer_id = reviewer_id
        decision.authority = authority

        decision.updated_at = self._timestamp()


        self._audit(
            decision,
            "REVIEWER_ASSIGNED"
        )



    def transition(
        self,
        decision_id: str,
        new_state: str
    ):

        decision = self._get(decision_id)


        allowed = self.VALID_STATES.get(
            decision.status,
            []
        )


        if new_state not in allowed:

            raise InvalidDecisionState(
                f"Cannot move "
                f"{decision.status} "
                f"to {new_state}"
            )


        decision.status = new_state

        decision.updated_at = self._timestamp()


        self._audit(
            decision,
            f"STATE_CHANGED:{new_state}"
        )



    def submit_decision(
        self,
        decision_id: str,
        decision_value: str,
        rationale: str,
        alternatives=None
    ):

        decision = self._get(decision_id)


        if not decision.reviewer_id:
            raise UnauthorizedDecision(
                "No reviewer assigned"
            )


        if not rationale:
            raise ValueError(
                "Decision rationale required"
            )


        decision.decision_value = decision_value

        decision.rationale = rationale

        decision.alternatives_considered = (
            alternatives or []
        )

        decision.updated_at = self._timestamp()


        self.transition(
            decision_id,
            "SUBMITTED"
        )



    def get_decision(
        self,
        decision_id: str
    ):

        return self._get(decision_id)



    def _get(
        self,
        decision_id
    ):

        if decision_id not in self.decisions:

            raise KeyError(
                "Decision not found"
            )

        return self.decisions[
            decision_id
        ]



    def _timestamp(self):

        return datetime.now(
            timezone.utc
        ).isoformat()



    def _audit(
        self,
        decision,
        action
    ):

        if self.audit_logger:

            self.audit_logger.log(
                {
                    "decision_id":
                        decision.decision_id,

                    "action":
                        action,

                    "timestamp":
                        self._timestamp()
                }
            )
