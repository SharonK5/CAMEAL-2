from ..base_stage import BaseStage
from ..stage_result import StageResult


class ApprovalCheckStage(BaseStage):

    name = "governance.approval_check"


    def execute(self, context):

        approval = (
            context.services
            .approval_engine
            .evaluate(
                context.execution_context
            )
        )


        return StageResult(
            success=True,
            output=approval,
            artifacts={
                "approval_requirement": approval
            }
        )
