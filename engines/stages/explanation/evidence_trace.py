from ..base_stage import BaseStage
from ..stage_result import StageResult


class EvidenceTraceStage(BaseStage):

    name = "explanation.evidence_trace"


    def execute(self, context):

        evidence = (
            context.execution_context
            .artifacts
            .get(
                "evidence"
            )
        )


        trace = (
            context.services
            .explanation_engine
            .build_evidence_trace(
                evidence
            )
        )


        return StageResult(
            success=True,
            output=trace,
            artifacts={
                "evidence_trace": trace
            }
        )
