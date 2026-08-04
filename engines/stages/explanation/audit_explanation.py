from ..base_stage import BaseStage
from ..stage_result import StageResult


class AuditExplanationStage(BaseStage):

    name = "explanation.audit_explanation"


    def execute(self, context):

        audit_record = (
            context.services
            .audit_engine
            .create_explanation_record(
                context.execution_context
            )
        )


        return StageResult(
            success=True,
            output=audit_record,
            artifacts={
                "audit_explanation": audit_record
            }
        )
