"""
CAMEAL Context Inference Trace

Tracks all inferred context values and their reasoning chain.
"""

from typing import Dict, Any, List
from datetime import datetime, timezone


class InferenceTrace:

    def __init__(self):
        self.records: List[Dict[str, Any]] = []

    def add(
        self,
        field: str,
        value: Any,
        source_field: str,
        source_value: Any,
        method: str,
        confidence: float = 1.0,
    ):

        self.records.append(
            {
                "field": field,
                "value": value,
                "derived_from": {
                    "field": source_field,
                    "value": source_value,
                },
                "method": method,
                "confidence": confidence,
                "timestamp": datetime.now(timezone.utc).isoformat(),
            }
        )

    def to_dict(self):
        return {"inferences": self.records}
