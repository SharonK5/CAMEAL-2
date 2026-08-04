class ConfidenceUpdateStage(BaseStage):

    name = "learning.confidence_update"


    def execute(self, context):

        calibration = (
            context.services
            .confidence_calibrator
            .analyze(
                context.artifacts["evaluation"]
            )
        )

        return StageResult(
            success=True,
            output=calibration,
            artifacts={
                "confidence_update": calibration
            }
        )
