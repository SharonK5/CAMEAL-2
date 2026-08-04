from ..base_stage import BaseStage
from ..stage_result import StageResult


class SeverityAnalysisStage(BaseStage):

    name = "governance.severity_analysis"


    def execute(self, context):

        assessment = (
            context.services
            .severity_engine
            .analyze(
                context.execution_context
            )
        )

        return StageResult(
            success=True,
            output=assessment,
            artifacts={
                "severity_assessment": assessment
            }
        )
