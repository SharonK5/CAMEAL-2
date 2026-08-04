from ..base_stage import BaseStage
from ..stage_result import StageResult


class ExplanationGenerationStage(BaseStage):

    name = "explanation.generation"


    def execute(self, context):

        explanation = (
            context.services
            .explanation_engine
            .generate(
                context.execution_context
            )
        )


        return StageResult(
            success=True,
            output=explanation,
            artifacts={
                "explanation": explanation
            }
        )
