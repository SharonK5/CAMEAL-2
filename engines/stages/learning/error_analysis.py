"""
Analyses failures and identifies improvement opportunities.
"""

from ..base_stage import BaseStage
from ..stage_result import StageResult


class ErrorAnalysisStage(BaseStage):

    name = "learning.error_analysis"


    def execute(self, context):

        metrics = (
            context.artifacts
            .get(
                "evaluation_metrics",
                {}
            )
        )


        feedback = (
            context.artifacts
            .get(
                "processed_feedback",
                []
            )
        )


        analyzer = (
            context.services
            .error_analyzer
        )


        analysis = (
            analyzer.analyze(
                feedback,
                metrics
            )
        )


        return StageResult(

            success=True,

            output=analysis,

            artifacts={
                "error_analysis": analysis
            }
        )
