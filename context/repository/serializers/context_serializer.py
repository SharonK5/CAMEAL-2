import json
from typing import Dict, Any


class ContextSerializer:
    @staticmethod
    def serialize(context: Dict[str, Any]) -> str:
        """Serialize context dict to JSON."""
        return json.dumps(context, default=str, indent=2)

    @staticmethod
    def deserialize(data: str) -> Dict[str, Any]:
        """Deserialize JSON to context dict."""
        return json.loads(data)
