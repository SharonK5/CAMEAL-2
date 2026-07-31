"""
Context Resolver – determines identity and lifecycle decisions.
"""

from typing import Optional, Dict, Any
from .context_snapshot import ContextSnapshot


class ContextResolver:
    def resolve(self, raw_data: Dict[str, Any]) -> Optional[str]:
        """
        Determine if this raw data refers to an existing context ID.
        If so, return the context ID; otherwise return None.
        """
        # For now, check if raw_data has a context_id field
        return raw_data.get("context_id")

    def should_update(self, existing: Optional[ContextSnapshot], new: Dict[str, Any]) -> bool:
        """
        Decide whether to update an existing context or create a new one.
        """
        if existing is None:
            return False
        # If new data has higher confidence or different values, update
        # Simple heuristic: if confidence improves, update.
        new_confidence = new.get("confidence", 0)
        existing_confidence = existing.context.get("confidence", 0)
        return new_confidence > existing_confidence
