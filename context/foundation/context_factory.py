"""
Central factory for creating context dictionaries.
"""

from copy import deepcopy
from datetime import datetime, timezone
from typing import Dict, Any, Optional
from uuid import uuid4


class ContextFactory:
    @staticmethod
    def utc_now() -> str:
        """Return current UTC timestamp in ISO format."""
        return datetime.now(timezone.utc).isoformat()

    @staticmethod
    def create(
        raw_data: Dict[str, Any],
        evidence_type: str = "unknown",
        context_id: Optional[str] = None,
    ) -> Dict[str, Any]:
        """
        Create a new context dictionary with standardised structure.
        Uses deepcopy to avoid mutating the raw input.
        """
        # Start with a deep copy of the raw data
        context = deepcopy(raw_data)

        # Core identifiers and timestamps
        context.setdefault("context_id", context_id or f"ctx-{uuid4().hex[:12]}")
        context.setdefault("evidence_type", evidence_type)
        context.setdefault("created_at", ContextFactory.utc_now())
        context.setdefault("updated_at", ContextFactory.utc_now())
        context.setdefault("context_state", "created")

        # Evidence-specific metadata (distinct from provenance)
        context.setdefault("evidence", {})
        context["evidence"].setdefault("type", evidence_type)
        context["evidence"].setdefault("confidence", None)

        # Metadata – versions, quality, flags
        metadata = context.setdefault("metadata", {})
        metadata.setdefault("versions", {
            "schema_version": None,
            "registry_version": None,
            "ontology_version": None,
            "engine_version": None,
        })
        metadata.setdefault("quality", {
            "score": None,
            "status": None,
            "issues": 0,
        })
        metadata.setdefault("flags", {
            "validated": False,
            "enriched": False,
            "inferred": False,
        })

        # Provenance – source and processing
        provenance = context.setdefault("provenance", {})
        provenance.setdefault("source", {
            "type": "unknown",
        })
        provenance.setdefault("processing", {
            "builder": None,
            "pipeline": [],
        })

        return context

    @staticmethod
    def update_timestamp(context: Dict[str, Any]) -> None:
        """Update the `updated_at` timestamp in-place."""
        context["updated_at"] = ContextFactory.utc_now()
