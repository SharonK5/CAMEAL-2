# ingestion/registry/execution/operation_registry.py
from __future__ import annotations

from dataclasses import dataclass
from typing import Callable, Any, List, Optional, Tuple

from core.registry import BaseRegistry, RegistryInfo, RegistryCategory


@dataclass(frozen=True, slots=True)
class OperationDefinition:
    """Metadata describing an ingestion operation."""
    name: str
    handler: Callable[..., Any]
    description: str = ""
    capability: Optional[str] = None
    tags: Tuple[str, ...] = ()


class OperationRegistry(BaseRegistry[OperationDefinition]):
    """Registry for executable operations."""

    def __init__(self, info: RegistryInfo | None = None) -> None:
        if info is None:
            info = RegistryInfo(
                name="operation",
                category=RegistryCategory.EXECUTION,
                version="1.0",
                owner="ingestion",
                description="Executable business operations.",
            )
        super().__init__(info)

    def register_operation(self, operation: OperationDefinition, version: str = "1.0") -> None:
        self.register(operation.name, operation, version=version)

    def resolve_handler(self, name: str, version: Optional[str] = None) -> Callable:
        operation = self.resolve(name, version)
        return operation.handler

    def list_by_capability(self, capability: str) -> List[OperationDefinition]:
        with self._lock:
            return [item.item for item in self._items.values() if item.item.capability == capability]
