"""
CAMEAL Context Construction Engine

Core engine that builds an enriched context from raw data using registry and ontology.
"""

from typing import Dict, Any, Optional
from datetime import datetime, timezone

from ..foundation.context_factory import ContextFactory
from ..registry.registry_service import RegistryService
from ..ontology.ontology_service import ContextOntologyService
from ..versioning.version import VERSION
from .stages import ContextStage, can_transition, InvalidContextTransition
from ..inference import InferenceTrace
from ..confidence import ContextConfidenceAggregator


class ContextConstructionEngine:
    """
    Builds an enriched context object from raw evidence.

    Responsibilities:
    - Creates a context object via ContextFactory.
    - Enriches spatial hierarchy using ontology (does not overwrite existing values).
    - Records inference trace for explainability.
    - Stamps metadata versions (top-level and nested).
    - Sets lifecycle stage to ENRICHED using controlled transition.
    - Records provenance (timestamp, source, dimension provenance).
    - Detects and records conflicts.
    - Computes overall confidence score (stores in confidence_score for validators).
    """

    def __init__(self, registry_service: RegistryService, ontology_service: ContextOntologyService):
        self.registry = registry_service
        self.ontology = ontology_service
        self._version = ".".join(map(str, VERSION)) if isinstance(VERSION, tuple) else str(VERSION)
        self._confidence_engine = ContextConfidenceAggregator()

    def build(
        self,
        raw_data: Dict[str, Any],
        evidence_type: str = "unknown",
        context_id: Optional[str] = None,
    ) -> Dict[str, Any]:
        """
        Build an enriched context.
        """
        # 1. Create base context
        context = ContextFactory.create(raw_data, evidence_type, context_id)

        # 2. Initialize inference trace
        trace = InferenceTrace()

        # 3. Enrich with ontology (records traces)
        self._enrich_with_ontology(context, trace)

        # 4. Stamp versions (top-level metadata)
        context.setdefault("metadata", {})
        registry_ver = self.registry.version if hasattr(self.registry, 'version') else "1.0.0"
        ontology_ver = self.ontology.version if hasattr(self.ontology, 'version') else "1.0.0"
        context["metadata"]["registry_version"] = registry_ver
        context["metadata"]["schema_version"] = self._version
        context["metadata"]["ontology_version"] = ontology_ver
        context["metadata"]["engine_version"] = self._version

        # Also keep nested versions for audit
        context["metadata"]["versions"] = {
            "registry_version": registry_ver,
            "schema_version": self._version,
            "ontology_version": ontology_ver,
            "engine_version": self._version,
        }

        # 5. Set lifecycle stage
        current_stage = context.get("context_stage", ContextStage.RAW.value)
        try:
            if current_stage != ContextStage.ENRICHED.value:
                can_transition(
                    ContextStage(current_stage),
                    ContextStage.ENRICHED
                )
            context["context_stage"] = ContextStage.ENRICHED.value
        except InvalidContextTransition as e:
            context["context_stage"] = ContextStage.ENRICHED.value
            context.setdefault("_warnings", []).append(f"Invalid lifecycle transition: {e}")

        # 6. Record provenance (preserve existing source if any)
        context.setdefault("provenance", {})
        context["provenance"].setdefault("source", {})
        context["provenance"]["source"].update({
            "type": "evidence",
            "evidence_type": evidence_type,
        })
        context["provenance"]["processing"] = {
            "builder": self.__class__.__name__,
            "engine_version": self._version,
        }
        # Add timestamp if missing
        if "timestamp" not in context["provenance"]:
            context["provenance"]["timestamp"] = datetime.now(timezone.utc).isoformat()

        # 7. Attach inference trace
        context["inference_trace"] = trace.export()

        # 8. Compute confidence
        confidence_result = self._confidence_engine.compute(context, trace.export())
        context["confidence"] = confidence_result
        context["confidence_score"] = confidence_result["overall"]  # for validators

        return context

    # ------------------------------------------------------------------
    # Enrichment methods
    # ------------------------------------------------------------------

    def _enrich_with_ontology(self, context: Dict[str, Any], trace: InferenceTrace) -> None:
        """Apply ontology enrichment to all dimensions."""
        if "spatial" in context:
            self._enrich_spatial_hierarchy(context, trace)

    def _enrich_spatial_hierarchy(self, context: Dict[str, Any], trace: InferenceTrace) -> None:
        """
        Fill missing spatial ancestors using ontology.
        Does not overwrite existing assignments.
        Detects conflicts and records inference trace.
        """
        spatial = context.get("spatial", {})
        conflicts = []

        for key, value in list(spatial.items()):
            if not isinstance(value, str):
                continue
            if not self.registry.has_entity(value):
                continue

            ancestors = self.ontology.get_ancestors(value)
            if not ancestors:
                continue

            for ancestor in ancestors:
                info = self.registry.get_entity(ancestor)
                if not info:
                    continue
                ancestor_type = info.get("type")
                if not ancestor_type:
                    continue

                if ancestor_type not in spatial:
                    spatial[ancestor_type] = ancestor
                    trace.record(
                        dimension="spatial",
                        field=ancestor_type,
                        value=ancestor,
                        rule="ancestor_resolution",
                        source="registry",
                        confidence=1.0,
                    )
                elif spatial[ancestor_type] != ancestor:
                    conflicts.append({
                        "dimension": "spatial",
                        "field": ancestor_type,
                        "provided": spatial[ancestor_type],
                        "inferred": ancestor,
                        "severity": "high",
                    })

            break  # process only the first entity found

        # Attach conflicts if any
        if conflicts:
            spatial.setdefault("_conflicts", []).extend(conflicts)

        # Add provenance for spatial dimension
        spatial["provenance"] = {
            "source": "registry" if ancestors else "unknown",
            "method": "ontology_resolution",
            "timestamp": datetime.now(timezone.utc).isoformat(),
        }

        context["spatial"] = spatial
