# ingestion/registry/execution/capability_registry.py
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, Any, List, Optional

from core.registry import BaseRegistry, RegistryInfo, RegistryCategory


@dataclass(frozen=True, slots=True)
class CapabilityDefinition:
    """Business capability exposed by the subsystem."""
    name: str
    description: str
    category: str = "general"
    parameters: Optional[Dict[str, Any]] = None
    returns: Optional[str] = None
    operation: Optional[str] = None
    workflow: Optional[str] = None
    metadata: Dict[str, Any] = field(default_factory=dict)


class CapabilityRegistry(BaseRegistry[CapabilityDefinition]):
    """Registry for business capabilities."""

    def __init__(self, info: RegistryInfo | None = None) -> None:
        if info is None:
            info = RegistryInfo(
                name="capability",
                category=RegistryCategory.EXECUTION,
                version="1.0",
                owner="ingestion",
                description="Business capabilities exposed by ingestion.",
            )
        super().__init__(info)

    def register_capability(self, capability: CapabilityDefinition, version: str = "1.0") -> None:
        self.register(capability.name, capability, version=version)

    def list_by_category(self, category: str) -> List[CapabilityDefinition]:
        with self._lock:
            return [item.item for item in self._items.values() if item.item.category == category]
