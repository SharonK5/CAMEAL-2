"""
Construction stage registrations.
"""


from .evidence_validation import EvidenceValidationStage
from .normalization import NormalizationStage
from .resolution import ResolutionStage
from .ontology_enrichment import OntologyEnrichmentStage
from .inference import InferenceStage
from .validation import ContextValidationStage
from .provenance import ProvenanceStage
from .metadata import MetadataStage
from .context_registration import ContextRegistrationStage



def register(stage_registry):

    stage_registry.register(
        EvidenceValidationStage()
    )

    stage_registry.register(
        NormalizationStage()
    )

    stage_registry.register(
        ResolutionStage()
    )

    stage_registry.register(
        OntologyEnrichmentStage()
    )

    stage_registry.register(
        InferenceStage()
    )

    stage_registry.register(
        ContextValidationStage()
    )

    stage_registry.register(
        ProvenanceStage()
    )

    stage_registry.register(
        MetadataStage()
    )

    stage_registry.register(
        ContextRegistrationStage()
    )
