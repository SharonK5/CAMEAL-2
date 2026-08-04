"""
Collects feedback signals from system interactions,
human reviewers, and external outcomes.
"""

from ..base_stage import BaseStage
from ..stage_result import StageResult


class FeedbackCollectionStage(BaseStage):

    name = "learning.feedback_collection"
    version = "1.0.0"


    def execute(self, context):

        feedback_service = (
            context.services
            .feedback
        )


        feedback = (
            feedback_service.collect(
                execution_id=
                context.execution_context.id
            )
        )


        return StageResult(

            success=True,

            output=feedback,

            artifacts={
                "feedback_records": feedback
            }
        )
