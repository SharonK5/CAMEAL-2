from .base_operation import BaseOperation


class ConstructContextOperation(BaseOperation):

    name = "construct_context"


    def build_pipeline(self):

        return [
            "evidence_validation",
            "normalization",
            "resolution",
            "ontology_enrichment",
            "inference",
            "validation",
            "provenance",
            "metadata",
            "context_registration"
        ]
