from ..base_stage import BaseStage
from ..stage_result import StageResult


class RiskAssessmentStage(BaseStage):

    name = "governance.risk_assessment"


    def execute(self, context):

        assessment = (
            context.services
            .risk_engine
            .assess(
                context.execution_context
            )
        )


        return StageResult(

            success=True,

            output=assessment,

            artifacts={
                "risk_assessment": assessment
            }
        )
