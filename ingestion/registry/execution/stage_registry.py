# ingestion/registry/execution/stage_registry.py
from __future__ import annotations

from typing import Optional, Type

from core.registry import BaseRegistry, RegistryInfo, RegistryCategory
from ingestion.contracts import Stage


class StageRegistry(BaseRegistry[Type[Stage]]):
    """Registry for atomic processing stages."""

    def __init__(self, info: RegistryInfo | None = None) -> None:
        if info is None:
            info = RegistryInfo(
                name="stage",
                category=RegistryCategory.EXECUTION,
                version="1.0",
                owner="ingestion",
                description="Atomic processing stages.",
            )
        super().__init__(info)

    def resolve_stage(self, name: str, version: Optional[str] = None) -> Type[Stage]:
        return self.resolve(name, version)

    def instantiate(self, name: str, version: Optional[str] = None) -> Stage:
        stage_class = self.resolve(name, version)
        return stage_class()
