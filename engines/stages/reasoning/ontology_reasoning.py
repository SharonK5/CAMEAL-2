"""
Ontology reasoning execution stage.

Uses ontology relationships,
concept hierarchies and semantic mappings.
"""

from ..base_stage import BaseStage
from ..stage_result import StageResult


class OntologyReasoningStage(BaseStage):

    name = "ontology_reasoning"
    version = "1.0.0"


    def execute(self, context):

        ontology_engine = (
            context.services
            .ontology_reasoner
        )

        result = ontology_engine.infer(
            context.artifacts
        )


        return StageResult(
            success=True,
            output=result,
            artifacts={
                "ontology_reasoning": result
            }
        )
