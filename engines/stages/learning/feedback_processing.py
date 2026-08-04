"""
Transforms raw feedback into learning-ready records.
"""

from ..base_stage import BaseStage
from ..stage_result import StageResult


class FeedbackProcessingStage(BaseStage):

    name = "learning.feedback_processing"


    def execute(self, context):

        raw_feedback = (
            context.artifacts
            .get(
                "feedback_records",
                []
            )
        )


        processor = (
            context.services
            .feedback_processor
        )


        processed = (
            processor.process(
                raw_feedback
            )
        )


        return StageResult(

            success=True,

            output=processed,

            artifacts={
                "processed_feedback": processed
            }
        )
