"""
ingestion/context/execution_context.py

Canonical execution context shared across the ingestion pipeline.

Responsibilities
----------------
- Hold mutable runtime state during ingestion.
- Provide a typed interface for stages.
- Record stage outputs, errors, warnings and execution progress.
- Expose runtime services.
- Track stage metrics and timing.
- Provide dictionary compatibility for legacy stages.

Does NOT
--------
- Execute stages.
- Contain business logic.
- Perform persistence.
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional, Set
from datetime import datetime, timezone

from ingestion.models import (
    Artifact,
    Document,
    IngestionRequest,
    Provenance,
)


class ExecutionContext:
    """
    Shared mutable execution state.

    Every stage receives this object and returns the
    same object after updating it.
    """

    def __init__(
        self,
        request: IngestionRequest,
        services: Optional[Dict[str, Any]] = None,
    ) -> None:

        # -------------------------------------------------
        # Request
        # -------------------------------------------------

        self.request = request

        # -------------------------------------------------
        # Runtime objects
        # -------------------------------------------------

        self.document: Optional[Document] = None

        self.artifact: Optional[Artifact] = None

        self.provenance: Optional[Provenance] = None

        # -------------------------------------------------
        # Runtime state - Namespaced metadata
        # -------------------------------------------------

        # Document-level metadata (e.g., user tags, global options)
        self.document_metadata: Dict[str, Any] = {}

        # Runtime state (e.g., current stage, execution flags)
        self.runtime_state: Dict[str, Any] = {}

        # Stage outputs (provenance-tracked)
        self.stage_outputs: Dict[str, Any] = {}

        # Stage metrics (timing, memory, counts)
        self.stage_metrics: Dict[str, Dict[str, Any]] = {}

        # Services
        self.services: Dict[str, Any] = services or {}

        # -------------------------------------------------
        # Diagnostics
        # -------------------------------------------------

        self.errors: List[str] = []

        self.warnings: List[str] = []

        # -------------------------------------------------
        # Execution tracking
        # -------------------------------------------------

        self.completed_stages: Set[str] = set()

        # Stage start times for timing calculation
        self._stage_start_times: Dict[str, float] = {}

    # =====================================================
    # Document Metadata
    # =====================================================

    def set_document_metadata(
        self,
        key: str,
        value: Any,
    ) -> None:
        """Set document-level metadata."""
        self.document_metadata[key] = value

    def get_document_metadata(
        self,
        key: str,
        default: Any = None,
    ) -> Any:
        """Get document-level metadata."""
        return self.document_metadata.get(key, default)

    # =====================================================
    # Runtime State
    # =====================================================

    def set_runtime_state(
        self,
        key: str,
        value: Any,
    ) -> None:
        """Set runtime state."""
        self.runtime_state[key] = value

    def get_runtime_state(
        self,
        key: str,
        default: Any = None,
    ) -> Any:
        """Get runtime state."""
        return self.runtime_state.get(key, default)

    # =====================================================
    # Stage Outputs
    # =====================================================

    def add_stage_output(
        self,
        stage_name: str,
        output: Any,
    ) -> None:
        """Add output from a stage."""
        self.stage_outputs[stage_name] = output

    def get_stage_output(
        self,
        stage_name: str,
        default: Any = None,
    ) -> Any:
        """Get output from a stage."""
        return self.stage_outputs.get(stage_name, default)

    def has_stage_output(
        self,
        stage_name: str,
    ) -> bool:
        """Check if a stage has output."""
        return stage_name in self.stage_outputs

    # =====================================================
    # Stage Metrics
    # =====================================================

    def start_stage_timer(
        self,
        stage_name: str,
    ) -> None:
        """Start timing a stage."""
        import time
        self._stage_start_times[stage_name] = time.time()

    def record_stage_metric(
        self,
        stage_name: str,
        key: str,
        value: Any,
    ) -> None:
        """Record a metric for a stage."""
        if stage_name not in self.stage_metrics:
            self.stage_metrics[stage_name] = {}
        self.stage_metrics[stage_name][key] = value

    def record_stage_duration(
        self,
        stage_name: str,
    ) -> None:
        """Record the duration of a stage in milliseconds."""
        import time
        if stage_name in self._stage_start_times:
            duration_ms = (time.time() - self._stage_start_times[stage_name]) * 1000
            self.record_stage_metric(stage_name, "duration_ms", duration_ms)

    def get_stage_metrics(
        self,
        stage_name: str,
    ) -> Dict[str, Any]:
        """Get all metrics for a stage."""
        return self.stage_metrics.get(stage_name, {})

    # =====================================================
    # Services
    # =====================================================

    def add_service(
        self,
        name: str,
        service: Any,
    ) -> None:
        """Add a service to the context."""
        self.services[name] = service

    def get_service(
        self,
        name: str,
        default: Any = None,
    ) -> Any:
        """Get a service from the context."""
        return self.services.get(name, default)

    # =====================================================
    # Errors
    # =====================================================

    def add_error(
        self,
        error: str,
    ) -> None:
        """Add an error."""
        self.errors.append(error)

    def clear_errors(self) -> None:
        """Clear all errors."""
        self.errors.clear()

    @property
    def has_errors(self) -> bool:
        """Check if there are any errors."""
        return bool(self.errors)

    @property
    def success(self) -> bool:
        """Check if execution was successful (no errors)."""
        return not self.errors

    # =====================================================
    # Warnings
    # =====================================================

    def add_warning(
        self,
        warning: str,
    ) -> None:
        """Add a warning."""
        self.warnings.append(warning)

    def clear_warnings(self) -> None:
        """Clear all warnings."""
        self.warnings.clear()

    @property
    def has_warnings(self) -> bool:
        """Check if there are any warnings."""
        return bool(self.warnings)

    # =====================================================
    # Stage lifecycle
    # =====================================================

    def mark_completed(
        self,
        stage_name: str,
    ) -> None:
        """Mark a stage as completed."""
        self.completed_stages.add(stage_name)

    def stage_completed(
        self,
        stage_name: str,
    ) -> bool:
        """Check if a stage has been completed."""
        return stage_name in self.completed_stages

    # =====================================================
    # Convenience properties
    # =====================================================

    @property
    def source_uri(self) -> str:
        """Get the source URI from the request."""
        return self.request.source_uri

    @property
    def source_type(self) -> str:
        """Get the source type from the request."""
        return self.request.source_type

    @property
    def ingestion_type(self) -> str:
        """Get the ingestion type from the request."""
        return self.request.ingestion_type

    # =====================================================
    # Reset (useful for tests)
    # =====================================================

    def reset(self) -> None:
        """Reset the context state (useful for tests)."""
        self.document = None
        self.artifact = None
        self.provenance = None
        self.document_metadata.clear()
        self.runtime_state.clear()
        self.stage_outputs.clear()
        self.stage_metrics.clear()
        self._stage_start_times.clear()
        self.errors.clear()
        self.warnings.clear()
        self.completed_stages.clear()

    # =====================================================
    # Legacy Compatibility
    #
    # Temporary adapter while migrating legacy stages.
    # These provide dictionary-style access to document_metadata.
    # Remove after all stages are migrated to use explicit methods.
    # -------------------------------------------------
    # =====================================================

    def __getitem__(self, key: str) -> Any:
        """Legacy: dictionary-style access to document_metadata."""
        return self.document_metadata[key]

    def __setitem__(self, key: str, value: Any) -> None:
        """Legacy: dictionary-style assignment to document_metadata."""
        self.document_metadata[key] = value

    def __delitem__(self, key: str) -> None:
        """Legacy: dictionary-style deletion from document_metadata."""
        del self.document_metadata[key]

    def __contains__(self, key: str) -> bool:
        """Legacy: 'in' operator for document_metadata."""
        return key in self.document_metadata

    def get(self, key: str, default: Any = None) -> Any:
        """Legacy: get from document_metadata with default."""
        return self.document_metadata.get(key, default)

    def update(self, values: Dict[str, Any]) -> None:
        """Legacy: update document_metadata with dict."""
        self.document_metadata.update(values)

    def keys(self) -> Any:
        """Legacy: keys of document_metadata."""
        return self.document_metadata.keys()

    def values(self) -> Any:
        """Legacy: values of document_metadata."""
        return self.document_metadata.values()

    def items(self) -> Any:
        """Legacy: items of document_metadata."""
        return self.document_metadata.items()

    def pop(self, key: str, default: Any = None) -> Any:
        """Legacy: pop from document_metadata."""
        return self.document_metadata.pop(key, default)

    # =====================================================
    # Debugging
    # =====================================================

    def __repr__(self) -> str:
        """Human-readable representation."""
        return (
            f"ExecutionContext("
            f"document={self.document is not None}, "
            f"artifact={self.artifact is not None}, "
            f"errors={len(self.errors)}, "
            f"warnings={len(self.warnings)}, "
            f"completed={len(self.completed_stages)}, "
            f"stage_outputs={len(self.stage_outputs)})"
        )

    def to_dict(self) -> Dict[str, Any]:
        """Convert context to dictionary for debugging."""
        return {
            "request": self.request.model_dump() if hasattr(self.request, "model_dump") else str(self.request),
            "document": self.document.model_dump() if self.document and hasattr(self.document, "model_dump") else str(self.document),
            "artifact": self.artifact.model_dump() if self.artifact and hasattr(self.artifact, "model_dump") else str(self.artifact),
            "provenance": self.provenance.model_dump() if self.provenance and hasattr(self.provenance, "model_dump") else str(self.provenance),
            "document_metadata": self.document_metadata,
            "runtime_state": self.runtime_state,
            "stage_outputs": self.stage_outputs,
            "stage_metrics": self.stage_metrics,
            "errors": self.errors,
            "warnings": self.warnings,
            "completed_stages": list(self.completed_stages),
            "services": list(self.services.keys()),
        }
