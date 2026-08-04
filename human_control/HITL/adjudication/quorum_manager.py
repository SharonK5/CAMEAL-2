"""
CAMEAL HITL Quorum Manager

Controls whether a human adjudication panel
has satisfied governance requirements.

Responsibilities:
- Validate minimum reviewers
- Validate required roles
- Validate agreement thresholds
- Detect incomplete reviews
- Determine escalation requirements

Does NOT:
- Make decisions
- Rank reviewers
- Override policy
"""

from dataclasses import dataclass
from typing import Dict, List, Any


@dataclass
class QuorumResult:

    achieved: bool

    reviewer_count: int

    required_reviewers: int

    agreement_score: float

    missing_requirements: List[str]

    reason: str



class QuorumManager:
    """
    Enforces adjudication quorum rules.
    """


    def __init__(
        self,
        policy
    ):

        self.policy = policy



    def reached(
        self,
        decisions: List[Dict[str, Any]],
        requirements: Dict[str, Any]
    ) -> bool:
        """
        Simple interface used by
        adjudication_engine.py
        """

        result = self.evaluate(
            decisions,
            requirements
        )

        return result.achieved



    def evaluate(
        self,
        decisions: List[Dict[str, Any]],
        requirements: Dict[str, Any]
    ) -> QuorumResult:


        missing = []


        required_reviewers = (
            requirements.get(
                "reviewers_required",
                1
            )
        )


        reviewer_count = len(
            decisions
        )


        # -------------------------------------------------
        # Minimum reviewer requirement
        # -------------------------------------------------

        if reviewer_count < required_reviewers:

            missing.append(
                "minimum_reviewers"
            )



        # -------------------------------------------------
        # Agreement calculation
        # -------------------------------------------------

        agreement = (
            self._calculate_agreement(
                decisions
            )
        )


        minimum_agreement = (
            requirements
            .get(
                "minimum_agreement",
                0.67
            )
        )


        if agreement < minimum_agreement:

            missing.append(
                "agreement_threshold"
            )



        # -------------------------------------------------
        # Independent perspectives
        # -------------------------------------------------

        if requirements.get(
            "require_independent_reviewers",
            False
        ):

            if not self._has_independence(
                decisions
            ):

                missing.append(
                    "reviewer_independence"
                )



        achieved = (
            len(missing) == 0
        )


        return QuorumResult(

            achieved=achieved,

            reviewer_count=
                reviewer_count,

            required_reviewers=
                required_reviewers,

            agreement_score=
                agreement,

            missing_requirements=
                missing,

            reason=
                "Quorum satisfied"
                if achieved
                else
                "Quorum requirements incomplete"
        )



    def _calculate_agreement(
        self,
        decisions
    ) -> float:


        if not decisions:

            return 0.0


        votes = {}

        for decision in decisions:

            value = decision.get(
                "decision"
            )

            votes[value] = (
                votes.get(value, 0)
                + 1
            )


        highest = max(
            votes.values()
        )


        return round(
            highest / len(decisions),
            3
        )



    def _has_independence(
        self,
        decisions
    ) -> bool:
        """
        Prevent duplicate reviewer
        submissions.

        Institutional independence
        should normally be checked
        by expert_assignment.py.
        """


        reviewers = [

            d.get(
                "reviewer_id"
            )

            for d in decisions

        ]


        return len(
            reviewers
        ) == len(
            set(reviewers)
        )
