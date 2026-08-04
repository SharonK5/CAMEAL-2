from ..base_stage import BaseStage
from ..stage_result import StageResult


class VotingStage(BaseStage):

    name = "governance.voting"


    def execute(self, context):

        vote_result = (
            context.services
            .voting_engine
            .execute(
                context.execution_context
            )
        )


        return StageResult(
            success=True,
            output=vote_result,
            artifacts={
                "vote_result": vote_result
            }
        )
