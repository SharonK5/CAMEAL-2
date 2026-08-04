from ..base_stage import BaseStage
from ..stage_result import StageResult


class DecisionGenerationStage(BaseStage):

    name = "governance.decision_generation"


    def execute(self, context):

        decision = (
            context.services
            .decision_engine
            .generate(
                context.execution_context
            )
        )


        return StageResult(
            success=True,
            output=decision,
            artifacts={
                "governance_decision": decision
            }
        )
