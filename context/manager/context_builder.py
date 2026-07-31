"""
Context Builder – assembles context from multiple sources.
"""

from typing import Dict, Any, Optional
from context.registry.registry_service import RegistryService
from context.ontology.ontology_service import ContextOntologyService
from .context_factory import ContextFactory


class ContextBuilder:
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
        # Auto‑stamp version metadata
        context["metadata"] = context.get("metadata", {})
        context["metadata"]["registry_version"] = self.registry_version
        context["metadata"]["schema_version"] = self.schema_version
        context["metadata"]["ontology_version"] = self.ontology_version
        return context

    def _enrich_with_ontology(self, context: Dict[str, Any]) -> None:
        if "spatial" in context:
            self._enrich_spatial_hierarchy(context["spatial"])
        # Add more enrichment as needed

    def _enrich_spatial_hierarchy(self, spatial: Dict[str, Any]) -> None:
        """
        Infers all missing parent levels from the deepest present entity.
        Uses recursion to fill the entire chain.
        """
        level_order = ["sub_county", "county", "region", "country"]
        # Find the deepest level present
        deepest = None
        for level in level_order:
            if level in spatial:
                deepest = level
                break
        if not deepest:
            return

        entity = spatial[deepest]
        print(f"DEBUG: Looking up entity '{entity}' for level '{deepest}'")

        if not self.registry.has_entity(entity):
            print(f"DEBUG: Entity '{entity}' not found in registry")
            return

        ancestors = self.ontology.get_ancestors(entity)
        print(f"DEBUG: Ancestors for '{entity}': {ancestors}")

        if not ancestors:
            return

        # Build hierarchy from root to leaf
        root = ancestors[-1]
        region = ancestors[-2] if len(ancestors) >= 2 else None
        county = ancestors[-3] if len(ancestors) >= 3 else None

        # Fill in missing levels
        if "country" not in spatial and root:
            spatial["country"] = root
            print(f"DEBUG: Added country='{root}'")
        if "region" not in spatial and region and region != root:
            spatial["region"] = region
            print(f"DEBUG: Added region='{region}'")
        if "county" not in spatial and county and county != region:
            spatial["county"] = county
            print(f"DEBUG: Added county='{county}'")
