"""
CAMEAL HITL Adjudication Case Manager

Manages the lifecycle of human review cases.

A case represents a situation where:
- AI confidence is insufficient
- conflicting evidence exists
- governance rules require human authority
- high-impact decisions require review

The Case Manager does not adjudicate.
It manages the process around adjudication.
"""

from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from typing import Dict, List, Optional
from uuid import uuid4


class CaseStatus(Enum):
    CREATED = "CREATED"
    TRIAGED = "TRIAGED"
    ASSIGNED = "ASSIGNED"
    UNDER_REVIEW = "UNDER_REVIEW"
    DECISION_PENDING = "DECISION_PENDING"
    ADJUDICATED = "ADJUDICATED"
    ESCALATED = "ESCALATED"
    CLOSED = "CLOSED"
    ARCHIVED = "ARCHIVED"


class CasePriority(Enum):
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"
    CRITICAL = "CRITICAL"


@dataclass
class AdjudicationCase:

    case_id: str

    case_type: str

    title: str

    description: str

    status: CaseStatus

    priority: CasePriority

    created_by: str

    evidence_refs: List[str] = field(
        default_factory=list
    )

    context_refs: List[str] = field(
        default_factory=list
    )

    assigned_to: Optional[str] = None

    decision_id: Optional[str] = None

    metadata: Dict = field(
        default_factory=dict
    )

    created_at: datetime = field(
        default_factory=lambda:
            datetime.now(timezone.utc)
    )

    updated_at: datetime = field(
        default_factory=lambda:
            datetime.now(timezone.utc)
    )


class CaseManager:

    """
    Controls HITL adjudication case lifecycle.
    """

    def __init__(self):

        self.cases: Dict[
            str,
            AdjudicationCase
        ] = {}


    def create_case(
        self,
        case_type: str,
        title: str,
        description: str,
        created_by: str,
        priority: CasePriority,
        evidence_refs=None,
        context_refs=None,
        metadata=None
    ) -> AdjudicationCase:


        case = AdjudicationCase(

            case_id=self._generate_case_id(),

            case_type=case_type,

            title=title,

            description=description,

            status=CaseStatus.CREATED,

            priority=priority,

            created_by=created_by,

            evidence_refs=evidence_refs or [],

            context_refs=context_refs or [],

            metadata=metadata or {}
        )


        self.cases[case.case_id] = case

        return case



    def get_case(
        self,
        case_id: str
    ) -> Optional[AdjudicationCase]:

        return self.cases.get(case_id)



    def update_status(
        self,
        case_id: str,
        status: CaseStatus
    ) -> AdjudicationCase:


        case = self._require_case(
            case_id
        )

        case.status = status

        case.updated_at = datetime.now(
            timezone.utc
        )

        return case



    def assign_case(
        self,
        case_id: str,
        reviewer_id: str
    ) -> AdjudicationCase:


        case = self._require_case(
            case_id
        )

        case.assigned_to = reviewer_id

        case.status = CaseStatus.ASSIGNED

        case.updated_at = datetime.now(
            timezone.utc
        )

        return case



    def attach_evidence(
        self,
        case_id: str,
        evidence_id: str
    ) -> AdjudicationCase:


        case = self._require_case(
            case_id
        )

        if evidence_id not in case.evidence_refs:

            case.evidence_refs.append(
                evidence_id
            )

        return case



    def attach_context(
        self,
        case_id: str,
        context_id: str
    ) -> AdjudicationCase:


        case = self._require_case(
            case_id
        )

        if context_id not in case.context_refs:

            case.context_refs.append(
                context_id
            )

        return case



    def close_case(
        self,
        case_id: str,
        decision_id: str
    ) -> AdjudicationCase:


        case = self._require_case(
            case_id
        )

        case.decision_id = decision_id

        case.status = CaseStatus.CLOSED

        case.updated_at = datetime.now(
            timezone.utc
        )

        return case



    def list_cases(
        self,
        status: Optional[CaseStatus] = None
    ) -> List[AdjudicationCase]:


        cases = list(
            self.cases.values()
        )

        if status:

            cases = [
                c for c in cases
                if c.status == status
            ]

        return cases



    def _generate_case_id(
        self
    ) -> str:

        return (
            f"CAMEAL-CASE-"
            f"{uuid4().hex[:12].upper()}"
        )



    def _require_case(
        self,
        case_id: str
    ) -> AdjudicationCase:


        case = self.cases.get(
            case_id
        )

        if not case:

            raise ValueError(
                f"Case not found: {case_id}"
            )

        return case
