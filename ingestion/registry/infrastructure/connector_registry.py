# ingestion/registry/infrastructure/connector_registry.py
from __future__ import annotations

from core.registry import BaseRegistry, RegistryInfo, RegistryCategory


class ConnectorRegistry(BaseRegistry):
    """Registry for external data source connectors."""

    def __init__(self, info: RegistryInfo | None = None) -> None:
        if info is None:
            info = RegistryInfo(
                name="connector",
                category=RegistryCategory.INFRASTRUCTURE,
                version="1.0",
                owner="ingestion",
                description="External data source connectors.",
            )
        super().__init__(info)
