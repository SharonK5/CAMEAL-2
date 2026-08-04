"""
Policy Recommendation Stage

Converts learning insights into governance
policy change proposals.

This stage does NOT modify policies.
"""


from ..base_stage import BaseStage
from ..stage_result import StageResult


class PolicyRecommendationStage(BaseStage):

    name = "learning.policy_recommendation"

    version = "1.0.0"


    def execute(self, context):

        learning_artifacts = (
            context.artifacts
        )


        proposal = (
            context.services
            .policy_recommendation_engine
            .generate(
                learning_artifacts
            )
        )


        return StageResult(

            success=True,

            output=proposal,

            artifacts={
                "policy_change_proposal": proposal
            }
        )
