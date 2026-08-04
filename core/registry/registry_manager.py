# core/registry/registry_manager.py
from __future__ import annotations

import yaml
import logging
from pathlib import Path
from typing import Dict, Optional, Type, TypeVar, Any, List, Tuple
from threading import RLock

from .base_registry import BaseRegistry, RegistryCategory, RegistryInfo

logger = logging.getLogger(__name__)
R = TypeVar("R", bound=BaseRegistry)


class RegistryManager:
    """
    Orchestrates multiple registries within a subsystem.

    Can load registry definitions from a YAML configuration file.
    """

    def __init__(self) -> None:
        self._registries: Dict[str, BaseRegistry] = {}
        self._lock = RLock()
        # Mapping of registry class names to actual classes (to be injected)
        self._registry_classes: Dict[str, Type[BaseRegistry]] = {}

    def register_registry_class(self, name: str, registry_class: Type[BaseRegistry]) -> None:
        """Register a registry class for later instantiation."""
        self._registry_classes[name] = registry_class

    def create_registry(self, name: str, info: RegistryInfo) -> BaseRegistry:
        """Instantiate a registry by name (must be registered via register_registry_class)."""
        if name not in self._registry_classes:
            raise KeyError(f"Registry class '{name}' not registered")
        cls = self._registry_classes[name]
        return cls(info)

    def add_registry(self, name: str, registry: BaseRegistry) -> None:
        """Add an already‑instantiated registry to the manager."""
        with self._lock:
            if name in self._registries:
                logger.warning(f"Overwriting registry '{name}'")
            self._registries[name] = registry

    def get_registry(self, name: str) -> BaseRegistry:
        with self._lock:
            if name not in self._registries:
                raise KeyError(f"Registry '{name}' not registered")
            return self._registries[name]

    def get_registry_typed(self, name: str, registry_type: Type[R]) -> R:
        registry = self.get_registry(name)
        if not isinstance(registry, registry_type):
            raise TypeError(
                f"Registry '{name}' is of type {type(registry).__name__}, "
                f"expected {registry_type.__name__}"
            )
        return registry

    def load_from_config(self, config_path: Path) -> None:
        """
        Load registry definitions from a YAML file.

        Expected format:
            registries:
              - name: stage
                class: StageRegistry
                category: execution
                version: "1.0"
                enabled: true
                dependencies: []
        """
        if not config_path.exists():
            raise FileNotFoundError(f"Registry config not found: {config_path}")

        with open(config_path, 'r') as f:
            config = yaml.safe_load(f)

        registries_config = config.get("registries", [])
        for entry in registries_config:
            if not entry.get("enabled", True):
                continue
            name = entry["name"]
            class_name = entry["class"]
            category = RegistryCategory(entry.get("category", "execution"))
            version = entry.get("version", "1.0")
            owner = entry.get("owner", "CAMEAL")
            dependencies = entry.get("dependencies", [])
            description = entry.get("description")

            if class_name not in self._registry_classes:
                raise KeyError(
                    f"Registry class '{class_name}' not registered. "
                    "Call register_registry_class() first."
                )

            info = RegistryInfo(
                name=name,
                category=category,
                version=version,
                owner=owner,
                dependencies=dependencies,
                description=description,
            )
            registry = self._registry_classes[class_name](info)
            self.add_registry(name, registry)

    def initialize_all(self, order: Optional[List[str]] = None) -> None:
        """
        Call load() on each registry.

        If order is provided, load in that order; otherwise alphabetical.
        """
        names = list(self._registries.keys())
        if order:
            ordered = [n for n in order if n in names]
            remaining = [n for n in names if n not in ordered]
            names_to_process = ordered + remaining
        else:
            names_to_process = sorted(names)

        for name in names_to_process:
            registry = self._registries[name]
            logger.info(f"Initialising registry '{name}'")
            try:
                registry.load()
            except Exception as e:
                logger.error(f"Failed to initialise registry '{name}': {e}")
                raise

    def list_registries(self) -> Dict[str, BaseRegistry]:
        with self._lock:
            return self._registries.copy()

    def describe_all(self) -> Dict[str, RegistryInfo]:
        """Return metadata for all registries."""
        with self._lock:
            return {name: reg.describe() for name, reg in self._registries.items()}
