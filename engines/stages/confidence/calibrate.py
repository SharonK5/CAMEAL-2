"""
Confidence calibration execution stage.
"""

from ..base_stage import BaseStage
from ..stage_result import StageResult


class ConfidenceCalibrationStage(BaseStage):
    """
    Calibrates confidence using
    historical performance feedback.
    """

    name = "confidence.calibrate"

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


        confidence = (
            context.artifacts
            .get(
                "aggregated_confidence"
            )
        )


        result = (
            confidence_service
            .calibrate(
                confidence
            )
        )


        return StageResult(

            success=True,

            output=result,

            artifacts={
                "calibrated_confidence": result
            }
        )
