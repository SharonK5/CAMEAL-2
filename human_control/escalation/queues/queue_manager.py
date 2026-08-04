"""
CAMEAL Escalation Queue Manager

Coordinates movement of escalation events between queues.

Responsibilities:
- Receive escalation events
- Validate queue routing
- Assign priority
- Send tasks to review queues
- Handle failures through DLQ
- Provide queue visibility

Does NOT:
- Calculate risk
- Determine escalation
- Approve decisions
"""

from datetime import datetime, timezone
from typing import Dict, Optional


from .escalation_queue import EscalationQueue
from .priority_queue import PriorityQueue
from .review_queue import ReviewQueue, ReviewTask
from .dead_letter_queue import (
    DeadLetterQueue,
    DeadLetterItem,
    FailureType
)



class QueueManager:
    """
    Central coordinator for CAMEAL escalation queues.
    """


    def __init__(
        self,
        escalation_queue: EscalationQueue,
        priority_queue: PriorityQueue,
        review_queue: ReviewQueue,
        dead_letter_queue: DeadLetterQueue
    ):

        self.escalation_queue = escalation_queue

        self.priority_queue = priority_queue

        self.review_queue = review_queue

        self.dead_letter_queue = dead_letter_queue



    def submit(
        self,
        escalation: Dict
    ) -> str:
        """
        Submit new escalation into queue system.
        """

        try:

            escalation_id = (
                self.escalation_queue.add(
                    escalation
                )
            )


            self.priority_queue.enqueue(
                escalation_id,
                escalation
            )


            return escalation_id


        except Exception as error:

            return self._send_to_dlq(
                escalation,
                FailureType.INVALID_PAYLOAD,
                str(error)
            )



    def route_to_review(
        self,
        escalation_id: str,
        escalation: Dict
    ) -> Optional[str]:
        """
        Convert escalation event into
        human review task.
        """

        try:

            task = ReviewTask(

                escalation_id=escalation_id,

                domain=(
                    escalation.get(
                        "domain",
                        "unknown"
                    )
                ),

                task_type=(
                    escalation.get(
                        "task_type",
                        "validation"
                    )
                ),

                priority=(
                    escalation["priority"]
                ),

                description=(
                    escalation.get(
                        "description",
                        "Human review required"
                    )
                ),

                reviewer_role=(
                    escalation.get(
                        "reviewer_role"
                    )
                )
            )


            return self.review_queue.add_review(
                task
            )


        except Exception as error:


            return self._send_to_dlq(

                escalation,

                FailureType.WORKFLOW_FAILURE,

                str(error)

            )



    def assign_reviewer(
        self,
        review_id: str,
        reviewer_id: str
    ) -> bool:
        """
        Assign human reviewer.
        """

        try:

            return self.review_queue.assign_reviewer(
                review_id,
                reviewer_id
            )


        except Exception:

            return False



    def process_failure(
        self,
        escalation: Dict,
        reason: str
    ) -> str:
        """
        Move failed escalation into DLQ.
        """

        return self._send_to_dlq(
            escalation,
            FailureType.WORKFLOW_FAILURE,
            reason
        )



    def queue_status(
        self
    ) -> Dict:
        """
        Provide operational visibility.
        """

        return {

            "timestamp":
                datetime.now(
                    timezone.utc
                ).isoformat(),


            "pending_reviews":
                len(
                    self.review_queue
                    .get_pending_reviews()
                ),


            "failed_items":
                len(
                    self.dead_letter_queue
                    .get_pending()
                )
        }



    def _send_to_dlq(
        self,
        escalation: Dict,
        failure_type: FailureType,
        reason: str
    ) -> str:
        """
        Internal DLQ handler.
        """

        item = DeadLetterItem(

            escalation_id=(
                escalation.get(
                    "id",
                    "unknown"
                )
            ),

            failure_type=failure_type,

            failure_reason=reason,

            original_payload=escalation,

            source_component=(
                "queue_manager"
            )
        )


        return self.dead_letter_queue.add(
            item
        )
