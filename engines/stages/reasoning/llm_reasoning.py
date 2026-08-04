"""
LLM reasoning execution stage.

Uses governed language models through
the AI model registry.
"""

from ..base_stage import BaseStage
from ..stage_result import StageResult


class LLMReasoningStage(BaseStage):

    name = "llm_reasoning"
    version = "1.0.0"


    def execute(self, context):

        llm_engine = (
            context.services
            .llm_reasoner
        )


        result = llm_engine.generate(
            context.artifacts
        )


        return StageResult(
            success=True,
            output=result,
            artifacts={
                "llm_reasoning": result
            }
        )
