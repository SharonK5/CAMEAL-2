"""
CAMEAL Inference Trace

Records every context enrichment decision.
"""

from datetime import datetime, timezone
from typing import Dict, Any, List


class InferenceTrace:
    def __init__(self):
        self.events: List[Dict[str, Any]] = []

    def record(
        self,
        dimension: str,
        field: str,
        value: Any,
        rule: str,
        source: str,
        confidence: float,
    ) -> None:
        self.events.append({
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "dimension": dimension,
            "field_added": field,
            "value": value,
            "rule": rule,
            "source": source,
            "confidence": confidence,
        })

    def export(self) -> List[Dict[str, Any]]:
        return self.events
