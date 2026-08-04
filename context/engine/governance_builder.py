"""
Core engine for building CAMEAL governance context from raw data.
"""
from typing import Dict, Any, Optional
from ..registry.registry_service import RegistryService
from ..ontology.ontology_service import ContextOntologyService
from ..manager.context_factory import ContextFactory


class GovernanceBuilder:
    def __init__(self, registry_service: RegistryService, ontology_service: ContextOntologyService):
        self.registry = registry_service
        self.ontology = ontology_service
        self.schema_version = "1.0.0"
        self.registry_version = "1.0.0"
        self.ontology_version = "1.0.0"

    def build(self, raw_data: Dict[str, Any], evidence_type: str = "unknown", context_id: Optional[str] = None) -> Dict[str, Any]:
        context = ContextFactory.create(raw_data, evidence_type, context_id)
        self._enrich_with_ontology(context)
        if "provenance" not in context:
            context["provenance"] = {"source": "inferred", "timestamp": context["created_at"], "version": "1.0.0"}
        context["metadata"] = context.get("metadata", {})
        context["metadata"]["registry_version"] = self.registry_version
        context["metadata"]["schema_version"] = self.schema_version
        context["metadata"]["ontology_version"] = self.ontology_version
        return context

    def _enrich_with_ontology(self, context: Dict[str, Any]) -> None:
        if "spatial" in context:
            self._enrich_spatial_hierarchy(context["spatial"])

    def _enrich_spatial_hierarchy(self, spatial: Dict[str, Any]) -> None:
        level_order = ["sub_county", "county", "region", "country"]
        deepest = next((lvl for lvl in level_order if lvl in spatial), None)
        if not deepest:
            return
        entity = spatial[deepest]
        if not self.registry.has_entity(entity):
            return
        ancestors = self.ontology.get_ancestors(entity)
        if not ancestors:
            return
        root = ancestors[-1]
        immediate = ancestors[0] if len(ancestors) >= 1 else None
        second = ancestors[1] if len(ancestors) >= 2 else None
        if "country" not in spatial and root:
            spatial["country"] = root
        if "region" not in spatial and immediate and immediate != root:
            spatial["region"] = immediate
        if "county" not in spatial and second:
            spatial["county"] = second
