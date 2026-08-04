from ..base_stage import BaseStage
from ..stage_result import StageResult


class ProvenanceStage(BaseStage):

    name = "provenance"


    def execute(self, context):

        builder = (
            context.services
            .provenance_builder
        )


        lineage = builder.build(
            context
        )


        return StageResult(
            success=True,
            artifacts={
                "provenance": lineage
            }
        )
