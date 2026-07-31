"""
Context Manager – main orchestrator.
"""

from typing import Dict, Any, Optional
from .context_builder import ContextBuilder
from .context_merger import ContextMerger
from .context_resolver import ContextResolver
from .context_lifecycle import ContextLifecycle, ContextLifecycleState
from .context_snapshot import ContextSnapshot
from .context_factory import ContextFactory
from context.validators.context_validator import ContextValidator
from context.infrastructure.cache.context_cache import ContextCache
from context.validators.validation_report import ValidationReport
from context.repository.repository_service import RepositoryService
from context.governance import GovernanceDecisionEngine


class ContextManager:
    def __init__(
        self,
        builder: ContextBuilder,
        validator: ContextValidator,
        cache: ContextCache,
        merger: ContextMerger = None,
        resolver: ContextResolver = None,
        repository: Optional[RepositoryService] = None,
    ):
        self.builder = builder
        self.validator = validator
        self.cache = cache
        self.merger = merger or ContextMerger()
        self.resolver = resolver or ContextResolver()
        self.repository = repository

    def process(self, raw_data: Dict[str, Any], evidence_type: str = "unknown") -> Dict[str, Any]:
        # 1. Build context
        context = self.builder.build(raw_data, evidence_type)

        # 2. Resolve identity
        existing_id = self.resolver.resolve(raw_data)
        existing_snapshot = self.cache.get(existing_id) if existing_id else None

        # 3. Decide whether to update or create new
        if existing_snapshot and self.resolver.should_update(existing_snapshot, context):
            merged_context = self.merger.merge(existing_snapshot.context, context)
            ContextFactory.update_timestamp(merged_context)
            context = merged_context
            lifecycle = ContextLifecycle(ContextLifecycleState.EXTRACTED)
        else:
            lifecycle = ContextLifecycle(ContextLifecycleState.NEW)

        # 4. Validate
        report = self.validator.validate(context)

        # 5. If valid, create snapshot and cache
        snapshot = None
        gate_result = None
        if report.is_valid():
            if existing_snapshot:
                new_version = self._bump_version(existing_snapshot.version)
                snapshot = ContextSnapshot(
                    context_id=context["context_id"],
                    context=context,
                    version=new_version,
                    parent_snapshot_id=existing_snapshot.snapshot_id,
                    metadata={"evidence_type": evidence_type},
                )
            else:
                snapshot = ContextSnapshot(
                    context_id=context["context_id"],
                    context=context,
                    metadata={"evidence_type": evidence_type},
                )
            self.cache.set(snapshot.context_id, snapshot)

            # Save to repository if available
            if self.repository and self.repository.should_store(report.is_valid()):
                self.repository.save_snapshot(snapshot)
                self.repository.save_context(context["context_id"], context, snapshot.version)

            # Transition lifecycle
            if existing_snapshot:
                lifecycle.transition_to(ContextLifecycleState.UPDATED)
            else:
                lifecycle.transition_to(ContextLifecycleState.VALIDATED)

            # 6. Evaluate governance using policy-driven decision engine
            confidence = context.get("confidence")
            if confidence:
                decision_engine = GovernanceDecisionEngine()
                gate_result = decision_engine.evaluate(
                    context=context,
                    confidence_result=confidence,
                    validation_report=report.to_dict()
                )
                context["governance_decision"] = gate_result

        return {
            "context_id": context["context_id"],
            "status": report.status.value,
            "valid": report.is_valid(),
            "snapshot": snapshot.to_dict() if snapshot else None,
            "report": report.to_dict(),
            "lifecycle_state": lifecycle.state.value,
            "governance_decision": gate_result,
        }

    def get(self, context_id: str) -> Optional[ContextSnapshot]:
        return self.cache.get(context_id)

    def _bump_version(self, version: str) -> str:
        parts = version.split(".")
        if len(parts) == 3:
            parts[2] = str(int(parts[2]) + 1)
            return ".".join(parts)
        return "1.0.1"
