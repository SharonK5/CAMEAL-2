"""
Symbolic reasoning execution stage.

Delegates deterministic rule-based reasoning
to the inference subsystem.
"""

from ..base_stage import BaseStage
from ..stage_result import StageResult


class SymbolicReasoningStage(BaseStage):

    name = "symbolic_reasoning"
    version = "1.0.0"


    def execute(self, context):

        reasoner = (
            context.services
            .symbolic_reasoner
        )

        result = reasoner.infer(
            context.artifacts
        )

        return StageResult(
            success=True,
            output=result,
            artifacts={
                "symbolic_reasoning": result
            }
        )
