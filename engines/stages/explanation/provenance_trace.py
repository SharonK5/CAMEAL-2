from ..base_stage import BaseStage
from ..stage_result import StageResult


class ProvenanceTraceStage(BaseStage):

    name = "explanation.provenance_trace"


    def execute(self, context):

        provenance = (
            context.services
            .provenance_builder
            .build(
                context.execution_context
            )
        )


        return StageResult(
            success=True,
            output=provenance,
            artifacts={
                "provenance_trace": provenance
            }
        )
