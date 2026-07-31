from __future__ import annotations
from dataclasses import dataclass, field
from typing import Any, Mapping

@dataclass(slots=True, frozen=True)
class SpatialContext:
    country: str = ""
    region: str = ""
    county: str = ""
    subcounty: str = ""
    ward: str = ""
    location: str = ""
    metadata: Mapping[str, Any] = field(default_factory=dict)

    def get(self, key: str, default: Any = None) -> Any:
        return self.metadata.get(key, default)

    def contains(self, key: str) -> bool:
        return key in self.metadata

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "SpatialContext":
        data_copy = data.copy()
        # If metadata is dict, keep as dict (Mapping)
        if "metadata" in data_copy and isinstance(data_copy["metadata"], dict):
            pass
        return cls(**data_copy)
