"""
Context Factory – centralised creation of context objects.
"""

from typing import Dict, Any, Optional
from uuid import uuid4
from datetime import datetime, timezone


class ContextFactory:
    @staticmethod
    def create(
        raw_data: Dict[str, Any],
        evidence_type: str = "unknown",
        context_id: Optional[str] = None,
    ) -> Dict[str, Any]:
        """
        Create a standardised context dictionary.
        """
        context = raw_data.copy()
        context["evidence_type"] = evidence_type
        context["context_id"] = context_id or f"ctx-{uuid4().hex[:12]}"
        context["created_at"] = datetime.now(timezone.utc).isoformat()
        context["updated_at"] = context["created_at"]

        # Ensure required top-level fields
        if "provenance" not in context:
            context["provenance"] = {
                "source": "unknown",
                "timestamp": context["created_at"],
                "version": "1.0.0",
            }

        if "metadata" not in context:
            context["metadata"] = {}

        return context

    @staticmethod
    def update_timestamp(context: Dict[str, Any]) -> Dict[str, Any]:
        context["updated_at"] = datetime.now(timezone.utc).isoformat()
        return context
