"""
CAMEAL HITL Expert Assignment Engine

Assigns qualified human experts to adjudication cases.

Selection dimensions:
- Domain competency
- Certification status
- Decision authority
- Jurisdiction
- Institutional role
- Availability
- Conflict-of-interest status
- Previous performance

The engine produces an explainable assignment decision.

It does not adjudicate cases.
"""

from dataclasses import dataclass, field
from typing import List, Dict, Any


@dataclass
class AssignmentCandidate:

    expert_id: str

    score: float

    matched_competencies: List[str]

    authority_match: bool

    jurisdiction_match: bool

    conflict_free: bool

    availability_status: str

    reasons: List[str] = field(
        default_factory=list
    )


@dataclass
class AssignmentResult:

    case_id: str

    assigned_experts: List[str]

    candidates_reviewed: int

    rationale: Dict[str, Any]

    status: str



class ExpertAssignmentEngine:
    """
    Assigns experts for HITL adjudication.
    """


    def __init__(
        self,
        expertise_registry,
        conflict_checker,
        authority_validator,
        availability_manager
    ):

        self.registry = expertise_registry

        self.conflict_checker = conflict_checker

        self.authority_validator = (
            authority_validator
        )

        self.availability_manager = (
            availability_manager
        )


    def assign(
        self,
        case: Dict[str, Any]
    ) -> AssignmentResult:


        candidates = (
            self._find_candidates(case)
        )


        ranked = (
            self._rank_candidates(
                candidates,
                case
            )
        )


        selected = (
            self._select_reviewers(
                ranked,
                case
            )
        )


        return AssignmentResult(

            case_id=case["case_id"],

            assigned_experts=[
                expert.expert_id
                for expert in selected
            ],

            candidates_reviewed=len(
                candidates
            ),

            rationale={
                "selection_method":
                    "competency_authority_based",

                "risk_level":
                    case.get(
                        "severity"
                    ),

                "required_domain":
                    case.get(
                        "domain"
                    )
            },

            status="ASSIGNED"
        )


    def _find_candidates(
        self,
        case
    ):

        candidates = []


        experts = (
            self.registry.get_all()
        )


        for expert in experts:


            if not self._domain_match(
                expert,
                case
            ):
                continue


            if not self._jurisdiction_match(
                expert,
                case
            ):
                continue


            if not self._authority_match(
                expert,
                case
            ):
                continue


            conflicts = (
                self.conflict_checker.check(
                    expert.expert_id,
                    case
                )
            )


            if conflicts:
                continue


            if not self.availability_manager.is_available(
                expert.expert_id
            ):
                continue


            candidates.append(
                expert
            )


        return candidates



    def _rank_candidates(
        self,
        experts,
        case
    ):

        ranked = []


        for expert in experts:


            score = 0

            reasons = []


            competency_score = (
                self._competency_score(
                    expert,
                    case
                )
            )


            score += competency_score * 0.4


            if self._authority_match(
                expert,
                case
            ):

                score += 0.25

                reasons.append(
                    "Authority matched"
                )


            if self._jurisdiction_match(
                expert,
                case
            ):

                score += 0.15

                reasons.append(
                    "Jurisdiction matched"
                )


            experience = getattr(
                expert,
                "experience_score",
                0
            )


            score += experience * 0.2


            ranked.append(

                AssignmentCandidate(

                    expert_id=
                        expert.expert_id,

                    score=
                        round(
                            score,
                            3
                        ),

                    matched_competencies=
                        expert.competencies,

                    authority_match=
                        True,

                    jurisdiction_match=
                        True,

                    conflict_free=
                        True,

                    availability_status=
                        "available",

                    reasons=reasons
                )
            )


        return sorted(
            ranked,
            key=lambda x:
                x.score,
            reverse=True
        )



    def _select_reviewers(
        self,
        ranked,
        case
    ):


        severity = case.get(
            "severity",
            "medium"
        )


        if severity == "critical":
            required = 3

        elif severity == "high":
            required = 2

        else:
            required = 1


        return ranked[:required]



    def _domain_match(
        self,
        expert,
        case
    ):

        return (
            case["domain"]
            in expert.domains
        )


    def _jurisdiction_match(
        self,
        expert,
        case
    ):

        jurisdiction = (
            case.get(
                "jurisdiction"
            )
        )

        return (
            jurisdiction is None
            or jurisdiction
            in expert.jurisdictions
        )


    def _authority_match(
        self,
        expert,
        case
    ):

        return self.authority_validator.validate(
            expert.expert_id,
            case["decision_type"]
        )


    def _competency_score(
        self,
        expert,
        case
    ):

        required = case.get(
            "required_competencies",
            []
        )

        matched = set(required).intersection(
            set(
                expert.competencies
            )
        )

        if not required:
            return 0.5

        return len(matched) / len(required)
