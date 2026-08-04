from ..base_stage import BaseStage
from ..stage_result import StageResult


class ConfidenceExplanationStage(BaseStage):

    name = "explanation.confidence_explanation"


    def execute(self, context):

        confidence = (
            context.execution_context
            .artifacts
            .get(
                "confidence"
            )
        )


        explanation = (
            context.services
            .confidence_engine
            .explain(
                confidence
            )
        )


        return StageResult(
            success=True,
            output=explanation,
            artifacts={
                "confidence_explanation": explanation
            }
        )
