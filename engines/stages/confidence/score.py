"""
Confidence scoring execution stage.
"""

from ..base_stage import BaseStage
from ..stage_result import StageResult


class ConfidenceScoreStage(BaseStage):
    """
    Calculates confidence score from evidence/context.
    """

    name = "confidence.score"

    version = "1.0.0"


    def execute(self, context):

        confidence_service = (
            context.services
            .get("confidence")
        )


        if confidence_service is None:
            return StageResult(
                success=False,
                errors=[
                    "Confidence service unavailable"
                ]
            )


        result = (
            confidence_service
            .score(
                context.execution_context
            )
        )


        return StageResult(

            success=True,

            output=result,

            artifacts={
                "confidence_score": result
            }
        )
