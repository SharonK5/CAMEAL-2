# ingestion/registry/governance/schema_registry.py
from __future__ import annotations

from typing import Dict, Any, Optional

from core.registry import BaseRegistry, RegistryInfo, RegistryCategory


class SchemaRegistry(BaseRegistry[Dict[str, Any]]):
    """Registry for data schemas."""

    def __init__(self, info: RegistryInfo | None = None) -> None:
        if info is None:
            info = RegistryInfo(
                name="schema",
                category=RegistryCategory.GOVERNANCE,
                version="1.0",
                owner="ingestion",
                description="Data schemas (evidence, context, chunk, etc.).",
            )
        super().__init__(info)

    def get_schema(self, name: str, version: Optional[str] = None) -> Dict[str, Any]:
        return self.resolve(name, version)
