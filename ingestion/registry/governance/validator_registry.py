# ingestion/registry/governance/validator_registry.py
from __future__ import annotations

from typing import Optional, Type

from core.registry import BaseRegistry, RegistryInfo, RegistryCategory
from ingestion.validators.base_validator import Validator


class ValidatorRegistry(BaseRegistry[Type[Validator]]):
    """Registry for validation components."""

    def __init__(self, info: RegistryInfo | None = None) -> None:
        if info is None:
            info = RegistryInfo(
                name="validator",
                category=RegistryCategory.GOVERNANCE,
                version="1.0",
                owner="ingestion",
                description="Validation components.",
            )
        super().__init__(info)

    def resolve_validator(self, name: str, version: Optional[str] = None) -> Type[Validator]:
        return self.resolve(name, version)

    def instantiate(self, name: str, version: Optional[str] = None, **kwargs) -> Validator:
        validator_class = self.resolve(name, version)
        return validator_class(**kwargs)
