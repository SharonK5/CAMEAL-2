from ..base_stage import BaseStage
from ..stage_result import StageResult


class ResolutionStage(BaseStage):

    name = "resolution"


    def execute(self, context):

        resolver = (
            context.services
            .resolver
        )


        resolved = resolver.resolve(
            context.artifacts
        )


        return StageResult(
            success=True,
            artifacts={
                "resolved_context": resolved
            }
        )
