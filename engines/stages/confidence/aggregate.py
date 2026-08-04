"""
Confidence aggregation execution stage.
"""

from ..base_stage import BaseStage
from ..stage_result import StageResult


class ConfidenceAggregationStage(BaseStage):
    """
    Combines confidence signals from
    multiple dimensions.
    """

    name = "confidence.aggregate"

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


        signals = (
            context.artifacts
            .get(
                "confidence_score"
            )
        )


        result = (
            confidence_service
            .aggregate(
                signals
            )
        )


        return StageResult(

            success=True,

            output=result,

            artifacts={
                "aggregated_confidence": result
            }
        )
