"""
CAMEAL HITL Adjudication Engine

Controls human adjudication lifecycle.

Responsibilities:
- Create adjudication cases
- Apply adjudication policy
- Trigger reviewer assignment
- Manage review lifecycle
- Enforce quorum requirements
- Capture decisions
- Escalate unresolved cases
- Register outcomes

Does NOT:
- Decide outcomes
- Override expert decisions
- Modify evidence
"""


from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Dict, List, Any



@dataclass
class AdjudicationCase:

    case_id: str

    case_type: str

    domain: str

    decision_type: str

    severity: str

    status: str

    evidence_ids: List[str]

    assigned_reviewers: List[str] = field(
        default_factory=list
    )

    decisions: List[Dict[str, Any]] = field(
        default_factory=list
    )

    metadata: Dict[str, Any] = field(
        default_factory=dict
    )

    created_at: str = field(
        default_factory=lambda:
        datetime.now(
            timezone.utc
        ).isoformat()
    )



@dataclass
class AdjudicationOutcome:

    case_id: str

    decision: str

    rationale: str

    reviewers: List[str]

    confidence: float

    status: str

    timestamp: str



class AdjudicationEngine:


    VALID_TRANSITIONS = {

        "CREATED": [
            "TRIAGED",
            "CANCELLED"
        ],

        "TRIAGED": [
            "ASSIGNED",
            "ESCALATED"
        ],

        "ASSIGNED": [
            "UNDER_REVIEW"
        ],

        "UNDER_REVIEW": [
            "DECISION_PENDING",
            "ESCALATED"
        ],

        "DECISION_PENDING": [
            "ADJUDICATED",
            "ESCALATED"
        ],

        "ADJUDICATED": [
            "ARCHIVED"
        ]
    }



    def __init__(
        self,
        expert_assignment,
        policy,
        quorum_manager,
        decision_manager,
        evidence_review,
        outcome_registry,
        audit_logger
    ):

        self.expert_assignment = (
            expert_assignment
        )

        self.policy = policy

        self.quorum_manager = (
            quorum_manager
        )

        self.decision_manager = (
            decision_manager
        )

        self.evidence_review = (
            evidence_review
        )

        self.outcome_registry = (
            outcome_registry
        )

        self.audit_logger = (
            audit_logger
        )

        self.cases = {}



    def create_case(
        self,
        payload: Dict[str, Any]
    ) -> AdjudicationCase:


        case = AdjudicationCase(

            case_id=
                payload["case_id"],

            case_type=
                payload["case_type"],

            domain=
                payload["domain"],

            decision_type=
                payload["decision_type"],

            severity=
                payload["severity"],

            status="CREATED",

            evidence_ids=
                payload.get(
                    "evidence_ids",
                    []
                ),

            metadata=
                payload.get(
                    "metadata",
                    {}
                )
        )


        self.cases[
            case.case_id
        ] = case


        self.audit_logger.record(
            case.case_id,
            "CASE_CREATED"
        )


        return case



    def triage(
        self,
        case_id: str
    ):


        case = self._get_case(
            case_id
        )


        requirements = (
            self.policy.evaluate(
                {
                    "severity":
                        case.severity,

                    "domain":
                        case.domain,

                    "decision_type":
                        case.decision_type
                }
            )
        )


        case.metadata[
            "requirements"
        ] = requirements


        self._transition(
            case,
            "TRIAGED"
        )


        return requirements



    def assign_reviewers(
        self,
        case_id
    ):


        case = self._get_case(
            case_id
        )


        result = (
            self.expert_assignment
            .assign(
                case.__dict__
            )
        )


        case.assigned_reviewers = (
            result.assigned_experts
        )


        self._transition(
            case,
            "ASSIGNED"
        )


        return result



    def begin_review(
        self,
        case_id
    ):

        case = self._get_case(
            case_id
        )


        evidence_package = (
            self.evidence_review
            .prepare(
                case.evidence_ids
            )
        )


        case.metadata[
            "evidence_package"
        ] = evidence_package


        self._transition(
            case,
            "UNDER_REVIEW"
        )


        return evidence_package



    def submit_review(
        self,
        case_id: str,
        reviewer_id: str,
        decision: str,
        rationale: str
    ):


        case = self._get_case(
            case_id
        )


        if reviewer_id not in (
            case.assigned_reviewers
        ):
            raise PermissionError(
                "Reviewer not assigned"
            )


        case.decisions.append(

            {
                "reviewer_id":
                    reviewer_id,

                "decision":
                    decision,

                "rationale":
                    rationale,

                "timestamp":
                    datetime.now(
                        timezone.utc
                    ).isoformat()
            }
        )


        self.audit_logger.record(
            case_id,
            {
                "action":
                    "REVIEW_SUBMITTED",

                "reviewer":
                    reviewer_id
            }
        )


        if self.quorum_manager.reached(
            case.decisions,
            case.metadata["requirements"]
        ):

            self._transition(
                case,
                "DECISION_PENDING"
            )


        return case.decisions



    def finalize(
        self,
        case_id
    ):


        case = self._get_case(
            case_id
        )


        decision = (
            self.decision_manager
            .aggregate(
                case.decisions
            )
        )


        outcome = AdjudicationOutcome(

            case_id=case.case_id,

            decision=
                decision["decision"],

            rationale=
                decision["rationale"],

            reviewers=
                case.assigned_reviewers,

            confidence=
                decision.get(
                    "confidence",
                    0
                ),

            status="ADJUDICATED",

            timestamp=
                datetime.now(
                    timezone.utc
                ).isoformat()
        )


        self.outcome_registry.store(
            outcome
        )


        self._transition(
            case,
            "ADJUDICATED"
        )


        return outcome



    def escalate(
        self,
        case_id,
        reason
    ):

        case = self._get_case(
            case_id
        )


        case.metadata[
            "escalation_reason"
        ] = reason


        self._transition(
            case,
            "ESCALATED"
        )



    def _transition(
        self,
        case,
        new_state
    ):


        allowed = (
            self.VALID_TRANSITIONS
            .get(
                case.status,
                []
            )
        )


        if new_state not in allowed:

            raise ValueError(
                f"Invalid transition "
                f"{case.status} -> {new_state}"
            )


        old = case.status

        case.status = new_state


        self.audit_logger.record(

            case.case_id,

            {
                "from":
                    old,

                "to":
                    new_state
            }
        )



    def _get_case(
        self,
        case_id
    ):

        if case_id not in self.cases:

            raise KeyError(
                "Adjudication case does not exist"
            )

        return self.cases[case_id]
