from ..base_stage import BaseStage
from ..stage_result import StageResult


class DecisionTraceStage(BaseStage):

    name = "explanation.decision_trace"


    def execute(self, context):

        decision = (
            context.execution_context
            .artifacts
            .get(
                "decision"
            )
        )


        trace = (
            context.services
            .explanation_engine
            .build_decision_trace(
                decision
            )
        )


        return StageResult(
            success=True,
            output=trace,
            artifacts={
                "decision_trace": trace
            }
        )
