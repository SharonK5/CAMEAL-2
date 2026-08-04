"""
CAMEAL Workload Balancer

Responsible for distributing escalation tasks
among qualified human reviewers while considering:

- current workload
- expertise
- severity
- availability
- jurisdiction

Does NOT:
- authorize reviewers
- make escalation decisions
- override governance rules
"""

from dataclasses import dataclass
from typing import List, Dict, Any


@dataclass
class Reviewer:

    reviewer_id: str
    role: str
    expertise: List[str]
    active_cases: int
    capacity: int
    availability: float


@dataclass
class AssignmentDecision:

    reviewer_id: str
    score: float
    reason: str



class WorkloadBalancer:


    def __init__(
        self,
        reviewers: List[Reviewer]
    ):

        self.reviewers = reviewers


    def select_reviewer(
        self,
        escalation: Dict[str, Any]
    ) -> AssignmentDecision:


        candidates = self._filter_candidates(
            escalation
        )


        if not candidates:

            raise Exception(
                "No suitable reviewer available"
            )


        ranked = sorted(
            candidates,
            key=lambda reviewer:
                self._calculate_score(
                    reviewer,
                    escalation
                ),
            reverse=True
        )


        selected = ranked[0]


        return AssignmentDecision(

            reviewer_id=
                selected.reviewer_id,

            score=
                self._calculate_score(
                    selected,
                    escalation
                ),

            reason=
                "Highest suitability score"
        )


    def _filter_candidates(
        self,
        escalation
    ):

        domain = escalation.get(
            "domain"
        )


        return [

            reviewer

            for reviewer in self.reviewers

            if domain in reviewer.expertise

            and reviewer.active_cases
            < reviewer.capacity

        ]


    def _calculate_score(
        self,
        reviewer,
        escalation
    ):

        capacity_score = (
            1 -
            (
                reviewer.active_cases /
                reviewer.capacity
            )
        )


        availability_score = (
            reviewer.availability
        )


        expertise_score = 1.0


        severity_weight = {

            "critical": 1.0,

            "high": 0.8,

            "warning": 0.5,

            "informational": 0.3

        }.get(
            escalation.get(
                "severity",
                "warning"
            ),
            0.5
        )


        return round(

            (
                capacity_score * 0.40
                +
                availability_score * 0.30
                +
                expertise_score * 0.30
            )
            *
            severity_weight,

            3
        )
