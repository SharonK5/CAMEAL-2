"""
context/engine/context_engine.py

Full pipeline orchestrator for CAMEAL context.
"""

from typing import Dict, Any, Optional
from ..gateway.validation_gateway import ValidationGateway, ValidationResult
from ..validators.context_validator import ContextValidator
from ..registry.context_registry import ContextRegistry
from ..ontology.inference_executor import InferenceExecutor  # to be implemented
from ..provenance.provenance_store import ProvenanceStore    # to be implemented
from ..events.event_publisher import EventPublisher          # to be implemented
from ..repository.context_repository import ContextRepository # to be implemented


class ContextEngine:
    """
    Orchestrates the full context lifecycle.
    """

    def __init__(
        self,
        context_validator: ContextValidator,
        inference_executor: Optional[InferenceExecutor] = None,
        provenance_store: Optional[ProvenanceStore] = None,
        event_publisher: Optional[EventPublisher] = None,
        repository: Optional[ContextRepository] = None,
    ):
        # Validation gateway
        self.gateway = ValidationGateway(context_validator)

        # Other components
        self.inference = inference_executor
        self.provenance = provenance_store
        self.events = event_publisher
        self.repository = repository

    def process(
        self,
        raw_context: Dict[str, Any],
        store_if_valid: bool = True,
        publish_event: bool = True
    ) -> Dict[str, Any]:
        """
        Execute the full pipeline:
        1. Extraction (assumes raw_context is already extracted)
        2. Normalization (assumes engine has normalisation logic)
        3. Resolution (assumes engine has resolution logic)
        4. Enrichment (inference)
        5. Validation (via gateway)
        6. If valid: provenance, storage, event
        7. Return result summary.
        """
        # --- 1. Extract & Normalize (stubbed) ---
        # In reality, these steps would call extraction and normalisation services.
        normalized = self._normalize(raw_context)

        # --- 2. Resolve (stubbed) ---
        resolved = self._resolve(normalized)

        # --- 3. Enrich (inference) ---
        if self.inference:
            enriched = self._enrich(resolved)
        else:
            enriched = resolved

        # --- 4. Validate ---
        result = self.gateway.validate(enriched)

        # --- 5. If valid, do downstream actions ---
        if result.is_valid:
            # a) Record provenance
            if self.provenance:
                self._record_provenance(enriched, result)

            # b) Store to repository
            if store_if_valid and self.repository:
                self._store(enriched, result)

            # c) Publish event
            if publish_event and self.events:
                self._publish_success(enriched, result)

            return {
                "status": "APPROVED",
                "result_id": result.result_id,
                "context_id": result.context_id,
                "quality_score": result.quality_score,
                "report": result.to_dict()
            }

        else:
            # Validation failed
            if self.events:
                self._publish_failure(enriched, result)

            return {
                "status": "FAILED",
                "result_id": result.result_id,
                "context_id": result.context_id,
                "errors": [issue.message for issue in result.report.errors],
                "report": result.to_dict()
            }

    # ------------------------------------------------------------------
    # Internal stubs (replace with actual implementations)
    # ------------------------------------------------------------------

    def _normalize(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """Placeholder: apply registry-based normalisation."""
        # In reality, call NormalizationService
        return context

    def _resolve(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """Placeholder: resolve IDs against registry."""
        # In reality, call ResolverService
        return context

    def _enrich(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """Apply inference rules to enrich context."""
        if self.inference:
            return self.inference.apply(context)
        return context

    def _record_provenance(self, context: Dict[str, Any], result: ValidationResult):
        """Store provenance record."""
        # Build provenance object from context and result
        provenance = {
            "context_id": result.context_id,
            "validated_at": result.validated_at,
            "result_id": result.result_id,
            "status": result.status.value,
            "source": context.get("provenance", {}).get("source", "unknown"),
            "registry_version": context.get("metadata", {}).get("registry_version"),
            "ontology_version": context.get("metadata", {}).get("ontology_version"),
        }
        self.provenance.record(provenance)

    def _store(self, context: Dict[str, Any], result: ValidationResult):
        """Persist validated context."""
        self.repository.save(context, result)

    def _publish_success(self, context: Dict[str, Any], result: ValidationResult):
        """Publish ContextValidated event."""
        event = {
            "event_type": "ContextValidated",
            "context_id": result.context_id,
            "status": "APPROVED",
            "quality_score": result.quality_score,
            "report_id": result.result_id,
            "timestamp": result.validated_at,
        }
        self.events.publish("context.validated", event)

    def _publish_failure(self, context: Dict[str, Any], result: ValidationResult):
        """Publish ValidationFailed event (could trigger HITL)."""
        event = {
            "event_type": "ValidationFailed",
            "context_id": result.context_id,
            "errors": [issue.message for issue in result.report.errors],
            "report_id": result.result_id,
            "timestamp": result.validated_at,
        }
        self.events.publish("context.validation.failed", event)
