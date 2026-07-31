"""
Context Service – application-facing API.
"""

from typing import Dict, Any, Optional
from .context_manager import ContextManager
from .context_snapshot import ContextSnapshot


class ContextService:
    def __init__(self, manager: ContextManager):
        self.manager = manager

    def process(self, raw_data: Dict[str, Any], evidence_type: str = "unknown") -> Dict[str, Any]:
        """
        Process raw data into a validated context.
        """
        return self.manager.process(raw_data, evidence_type)

    def get_context(self, context_id: str) -> Optional[Dict[str, Any]]:
        snapshot = self.manager.get(context_id)
        return snapshot.to_dict() if snapshot else None
