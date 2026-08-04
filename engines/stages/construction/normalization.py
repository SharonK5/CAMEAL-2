from ..base_stage import BaseStage
from ..stage_result import StageResult


class NormalizationStage(BaseStage):

    name = "normalization"


    def execute(self, context):

        pipeline = (
            context.services
            .normalization_pipeline
        )


        normalized = pipeline.run(
            context.input
        )


        return StageResult(
            success=True,
            artifacts={
                "normalized_context": normalized
            }
        )
