from __future__ import annotations

from typing import Optional, List, Dict, Any

from core.registry import (
    BaseRegistry,
    RegistryInfo,
    RegistryCategory,
)


class ProviderRegistry(BaseRegistry):
    """
    Registry for concrete provider implementations (storage, embeddings, OCR, etc.).
    """

    def __init__(
        self,
        info: RegistryInfo | None = None,
    ) -> None:
        
        if info is None:
            info = RegistryInfo(
                name="provider",
                category=RegistryCategory.INFRASTRUCTURE,
                version="1.0",
                owner="ingestion",
                description="Storage, embedding, and OCR providers.",
            )
        super().__init__(info)

    def register(
        self,
        name: str,
        provider_class: type,
        replace: bool = False,
    ) -> None:
        """
        Register a provider.
        """
        if replace and self.exists(name):
            self.remove(name)
        
        super().register(name, provider_class)

    def resolve(
        self,
        name: str = "default",
    ) -> type:
        """
        Resolve a provider by name.
        """
        if not self.exists(name):
            raise KeyError(
                f"No provider registered with name: {name}"
            )
        
        return super().resolve(name)

    def list_providers(self) -> List[str]:
        """
        List all registered provider names.
        """
        return [item.item.__name__ for item in self.list_metadata()]

    def unregister_provider(
        self,
        name: str,
    ) -> None:
        """
        Unregister a provider.
        """
        self.remove(name)
