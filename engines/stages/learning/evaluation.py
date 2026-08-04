"""
Evaluates system performance based on feedback.
"""

from ..base_stage import BaseStage
from ..stage_result import StageResult


class EvaluationStage(BaseStage):

    name = "learning.evaluation"


    def execute(self, context):

        feedback = (
            context.artifacts
            .get(
                "processed_feedback",
                []
            )
        )


        evaluator = (
            context.services
            .evaluator
        )


        metrics = (
            evaluator.evaluate(
                feedback
            )
        )


        return StageResult(

            success=True,

            output=metrics,

            artifacts={
                "evaluation_metrics": metrics
            }
        )
