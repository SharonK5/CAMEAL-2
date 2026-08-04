from ..base_stage import BaseStage
from ..stage_result import StageResult


class EvidenceValidationStage(BaseStage):

    name = "evidence_validation"


    def execute(self, context):

        validator = (
            context.services
            .evidence_validator
        )

        result = validator.validate(
            context.input
        )


        return StageResult(
            success=result.valid,
            output=result,
            artifacts={
                "validated_evidence": result
            }
        )
