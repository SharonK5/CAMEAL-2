from ..base_stage import BaseStage
from ..stage_result import StageResult


class ContextValidationStage(BaseStage):

    name = "validation"


    def execute(self, context):

        validator = (
            context.services
            .context_validator
        )


        result = validator.validate(
            context.artifacts
        )


        return StageResult(
            success=result.valid,
            artifacts={
                "validation": result
            }
        )
