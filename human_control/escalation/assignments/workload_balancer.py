"""
CAMEAL Workload Balancer

Manages reviewer capacity and assignment distribution.

Responsibilities:
- Track active reviewer workload
- Filter unavailable reviewers
- Balance assignments fairly
- Prevent reviewer overload
- Support SLA-aware routing

Does NOT:
- Determine escalation severity
- Evaluate expertise
- Approve decisions
"""

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Dict, List, Optional


@dataclass
class ReviewerCapacity:

    reviewer_id: str

    max_active_reviews: int = 10

    active_reviews: int = 0

    completed_reviews: int = 0

    last_assignment: Optional[datetime] = None

    availability: bool = True



class WorkloadBalancer:
    """
    Balances human review assignments.
    """


    def __init__(
        self,
        reviewer_capacity: List[ReviewerCapacity]
    ):

        self.reviewers = {
            reviewer.reviewer_id: reviewer
            for reviewer in reviewer_capacity
        }


    def filter_available(
        self,
        candidates: List
    ) -> List:
        """
        Remove unavailable or overloaded reviewers.
        """

        available = []


        for candidate in candidates:

            reviewer = self.reviewers.get(
                candidate.expert_id
            )


            if not reviewer:
                continue


            if (
                reviewer.availability
                and reviewer.active_reviews
                <
                reviewer.max_active_reviews
            ):

                available.append(
                    candidate
                )


        return available



    def select_best(
        self,
        candidates: List
    ):
        """
        Select best candidate considering:
        expertise score + workload.
        """

        if not candidates:

            raise Exception(
                "No available reviewers"
            )


        ranked = []


        for candidate in candidates:

            reviewer = self.reviewers[
                candidate.expert_id
            ]


            workload_ratio = (
                reviewer.active_reviews /
                reviewer.max_active_reviews
            )


            # Lower workload increases score
            workload_score = (
                1 - workload_ratio
            )


            final_score = (
                (candidate.score * 0.75)
                +
                (workload_score * 0.25)
            )


            ranked.append(
                (
                    candidate.expert_id,
                    final_score
                )
            )


        ranked.sort(
            key=lambda x: x[1],
            reverse=True
        )


        return ranked[0][0]



    def assign(
        self,
        reviewer_id: str
    ) -> bool:
        """
        Increase reviewer workload.
        """

        reviewer = self.reviewers.get(
            reviewer_id
        )


        if not reviewer:
            return False


        reviewer.active_reviews += 1

        reviewer.last_assignment = (
            datetime.now(timezone.utc)
        )


        return True



    def complete(
        self,
        reviewer_id: str
    ) -> bool:
        """
        Reduce active workload after completion.
        """

        reviewer = self.reviewers.get(
            reviewer_id
        )


        if not reviewer:
            return False


        if reviewer.active_reviews > 0:

            reviewer.active_reviews -= 1


        reviewer.completed_reviews += 1


        return True



    def workload_report(
        self
    ) -> Dict:
        """
        Operational visibility.
        """

        return {

            reviewer_id: {

                "active":
                    reviewer.active_reviews,

                "capacity":
                    reviewer.max_active_reviews,

                "utilization":
                    round(
                        reviewer.active_reviews /
                        reviewer.max_active_reviews,
                        2
                    )

            }

            for reviewer_id, reviewer
            in self.reviewers.items()

        }
