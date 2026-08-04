from ..base_stage import BaseStage
from ..stage_result import StageResult


class ReasoningTraceStage(BaseStage):

    name = "explanation.reasoning_trace"


    def execute(self, context):

        reasoning = (
            context.execution_context
            .artifacts
            .get(
                "reasoning_result"
            )
        )


        trace = (
            context.services
            .explanation_engine
            .build_reasoning_trace(
                reasoning
            )
        )


        return StageResult(
            success=True,
            output=trace,
            artifacts={
                "reasoning_trace": trace
            }
        )
