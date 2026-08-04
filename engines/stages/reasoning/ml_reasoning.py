"""
Machine learning reasoning stage.

Executes predictive or probabilistic inference
using registered models.
"""

from ..base_stage import BaseStage
from ..stage_result import StageResult


class MLReasoningStage(BaseStage):

    name = "ml_reasoning"
    version = "1.0.0"


    def execute(self, context):

        model_engine = (
            context.services
            .ml_reasoner
        )


        result = model_engine.predict(
            context.artifacts
        )


        return StageResult(
            success=True,
            output=result,
            artifacts={
                "ml_reasoning": result
            }
        )
