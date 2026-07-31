from typing import Any, Dict, Type, Set, Optional

class MetadataSchema:
    def __init__(self, allowed_keys: Dict[str, Type], allowed_values: Optional[Dict[str, Set[Any]]] = None, required_keys: Optional[Set[str]] = None):
        self.allowed_keys = allowed_keys
        self.allowed_values = allowed_values or {}
        self.required_keys = required_keys or set()

    def validate(self, metadata: tuple[tuple[str, Any], ...]) -> None:
        metadata_dict = dict(metadata)
        for key in self.required_keys:
            if key not in metadata_dict:
                raise ValueError(f"Missing required metadata key: '{key}'")
        for key, value in metadata_dict.items():
            if key not in self.allowed_keys:
                raise ValueError(f"Unexpected metadata key: '{key}'")
            expected_type = self.allowed_keys[key]
            if not isinstance(value, expected_type):
                raise ValueError(f"Metadata key '{key}' must be of type {expected_type.__name__}, got {type(value).__name__}")
            if key in self.allowed_values and value not in self.allowed_values[key]:
                raise ValueError(f"Metadata key '{key}' has invalid value '{value}'. Allowed: {self.allowed_values[key]}")

DEFAULT_METADATA_SCHEMA = MetadataSchema(
    allowed_keys={"source": str, "version": int, "department": str, "request_id": str},
    allowed_values={"source": {"yaml", "api", "manual", "cli"}},
    required_keys={"source"},
)
