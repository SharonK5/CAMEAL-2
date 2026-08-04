from ..base_stage import BaseStage
from ..stage_result import StageResult


class HITLRoutingStage(BaseStage):

    name = "governance.hitl_routing"


    def execute(self, context):

        review_task = (
            context.services
            .hitl_manager
            .route(
                context.execution_context
            )
        )


        return StageResult(
            success=True,
            output=review_task,
            artifacts={
                "review_task": review_task
            }
        )
