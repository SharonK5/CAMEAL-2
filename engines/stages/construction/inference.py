from ..base_stage import BaseStage
from ..stage_result import StageResult


class InferenceStage(BaseStage):

    name = "inference"


    def execute(self, context):

        engine = (
            context.services
            .inference_manager
        )


        inference_result = engine.run(
            context.artifacts
        )


        return StageResult(
            success=True,
            artifacts={
                "inference_result": inference_result
            }
        )
