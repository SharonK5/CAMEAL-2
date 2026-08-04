from ..base_stage import BaseStage
from ..stage_result import StageResult


class OntologyEnrichmentStage(BaseStage):

    name = "ontology_enrichment"


    def execute(self, context):

        ontology = (
            context.services
            .ontology_registry
        )


        enriched = ontology.enrich(
            context.artifacts[
                "resolved_context"
            ]
        )


        return StageResult(
            success=True,
            artifacts={
                "ontology_context": enriched
            }
        )
