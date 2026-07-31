from __future__ import annotations
from dataclasses import dataclass, field
from typing import Any, Mapping

@dataclass(slots=True, frozen=True)
class JurisdictionalContext:
    authority: str = ""
    metadata: Mapping[str, Any] = field(default_factory=dict)

    def get(self, key: str, default: Any = None) -> Any:
        return self.metadata.get(key, default)

    def contains(self, key: str) -> bool:
        return key in self.metadata

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "JurisdictionalContext":
        data_copy = data.copy()
        if "metadata" in data_copy and isinstance(data_copy["metadata"], dict):
            pass
        return cls(**data_copy)
