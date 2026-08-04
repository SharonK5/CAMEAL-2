from ..base_stage import BaseStage
from ..stage_result import StageResult


class PolicyEvaluationStage(BaseStage):

    name = "governance.policy_evaluation"


    def execute(self, context):

        governance_context = (
            context.execution_context
            .artifacts
            .get("context")
        )


        result = (
            context.services
            .policy_service
            .evaluate(
                governance_context
            )
        )


        return StageResult(

            success=True,

            output=result,

            artifacts={
                "policy_assessment": result
            }
        )
