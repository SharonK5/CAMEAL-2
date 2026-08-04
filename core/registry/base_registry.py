# core/registry/base_registry.py
from __future__ import annotations

from dataclasses import dataclass, field
from threading import RLock
from typing import Dict, Generic, Iterable, Optional, TypeVar, Any, List, Union

from .categories import RegistryCategory  # import from the canonical enum

T = TypeVar("T")


@dataclass
class RegistryInfo:
    """Metadata about a registry."""

    name: str
    category: RegistryCategory
    version: str = "1.0"
    owner: str = "CAMEAL"
    dependencies: List[str] = field(default_factory=list)
    description: Optional[str] = None
    registered_count: int = 0


@dataclass(frozen=True, slots=True)
class RegistryItem:
    """An item stored in a registry with its version and enablement status."""

    name: str
    version: str
    item: Any
    enabled: bool = True

    @property
    def key(self) -> str:
        return f"{self.name}@{self.version}"


class BaseRegistry(Generic[T]):
    """
    Generic thread‑safe registry for items of type T.

    Supports:
    - Registration with versioning (default version "1.0")
    - Resolution by name or name+version
    - Enable/disable of specific versions
    - Consistent interface across all subsystems
    """

    def __init__(self, info: RegistryInfo) -> None:
        self._info = info
        # key = "name@version" -> RegistryItem
        self._items: Dict[str, RegistryItem] = {}
        # name -> list of keys (for version indexing)
        self._name_index: Dict[str, List[str]] = {}
        self._lock = RLock()

    # ---------- Core Registry Methods ----------

    def register(
        self,
        name: str,
        item: T,
        version: str = "1.0",
        replace: bool = False,
        enabled: bool = True,
    ) -> None:
        """
        Register an item with a version. Replaces if replace=True and version exists.
        """
        key = f"{name}@{version}"
        with self._lock:
            if not replace and key in self._items:
                raise KeyError(f"Item '{name}' version '{version}' already registered")
            self._items[key] = RegistryItem(name=name, version=version, item=item, enabled=enabled)
            if name not in self._name_index:
                self._name_index[name] = []
            if key not in self._name_index[name]:
                self._name_index[name].append(key)
            self._info.registered_count = len(self._items)

    def register_many(
        self,
        items: Iterable[tuple[str, T, Optional[str], Optional[bool]]],
        replace: bool = False,
    ) -> None:
        """
        Register multiple items.

        Each item is a tuple: (name, item, version, enabled)
        """
        for name, item, version, enabled in items:
            self.register(name, item, version or "1.0", replace=replace, enabled=enabled or True)

    def resolve(self, name: str, version: Optional[str] = None) -> T:
        """
        Resolve an item by name and optional version.

        If version is not provided, returns the latest (highest semantic version) enabled item.
        """
        with self._lock:
            if version:
                key = f"{name}@{version}"
                if key not in self._items:
                    raise KeyError(f"Item '{name}' version '{version}' not found")
                item = self._items[key]
                if not item.enabled:
                    raise ValueError(f"Item '{name}' version '{version}' is disabled")
                return item.item

            if name not in self._name_index:
                raise KeyError(f"Item '{name}' not found")
            keys = self._name_index[name]
            # Sort by semantic version (split by ".")
            def version_key(k: str) -> tuple[int, ...]:
                v = k.split("@")[-1]
                return tuple(int(x) for x in v.split("."))
            # Only consider enabled versions
            enabled_keys = [k for k in keys if self._items[k].enabled]
            if not enabled_keys:
                raise ValueError(f"No enabled versions for '{name}'")
            latest_key = sorted(enabled_keys, key=version_key)[-1]
            return self._items[latest_key].item

    def get_metadata(self, name: str, version: Optional[str] = None) -> RegistryItem:
        """Retrieve metadata for an item (including version, enabled status)."""
        with self._lock:
            if version:
                key = f"{name}@{version}"
                if key not in self._items:
                    raise KeyError(f"Item '{name}' version '{version}' not found")
                return self._items[key]
            if name not in self._name_index:
                raise KeyError(f"Item '{name}' not found")
            keys = self._name_index[name]
            latest_key = sorted(keys, key=lambda k: tuple(int(x) for x in k.split("@")[-1].split(".")))[-1]
            return self._items[latest_key]

    def exists(self, name: str, version: Optional[str] = None) -> bool:
        """Check if an item exists (optionally with a specific version)."""
        with self._lock:
            if version:
                return f"{name}@{version}" in self._items
            return name in self._name_index

    def list(self) -> List[T]:
        """Return all enabled items as a list (no metadata)."""
        with self._lock:
            return [item.item for item in self._items.values() if item.enabled]

    def list_metadata(self) -> List[RegistryItem]:
        """Return metadata for all registered items (including disabled)."""
        with self._lock:
            return list(self._items.values())

    def list_versions(self, name: str) -> List[str]:
        """List all registered versions of an item."""
        with self._lock:
            return [k.split("@")[-1] for k in self._name_index.get(name, [])]

    def enable(self, name: str, version: str = "1.0") -> None:
        """Enable a specific version of an item."""
        key = f"{name}@{version}"
        with self._lock:
            if key not in self._items:
                raise KeyError(f"Item '{name}' version '{version}' not found")
            self._items[key].enabled = True

    def disable(self, name: str, version: str = "1.0") -> None:
        """Disable a specific version of an item."""
        key = f"{name}@{version}"
        with self._lock:
            if key not in self._items:
                raise KeyError(f"Item '{name}' version '{version}' not found")
            self._items[key].enabled = False

    def remove(self, name: str, version: Optional[str] = None) -> None:
        """Remove an item (all versions if version not specified)."""
        with self._lock:
            if version:
                key = f"{name}@{version}"
                self._items.pop(key, None)
                if name in self._name_index:
                    self._name_index[name] = [k for k in self._name_index[name] if k != key]
            else:
                if name in self._name_index:
                    for key in self._name_index[name]:
                        self._items.pop(key, None)
                    self._name_index.pop(name, None)
            self._info.registered_count = len(self._items)

    def clear(self) -> None:
        """Remove all items."""
        with self._lock:
            self._items.clear()
            self._name_index.clear()
            self._info.registered_count = 0

    def count(self) -> int:
        """Return the number of registered items (all versions)."""
        with self._lock:
            return len(self._items)

    def __len__(self) -> int:
        return self.count()

    def __contains__(self, name: str) -> bool:
        return self.exists(name)

    # ---------- Metadata ----------

    def describe(self) -> RegistryInfo:
        """Return metadata about the registry."""
        return RegistryInfo(
            name=self._info.name,
            category=self._info.category,
            version=self._info.version,
            owner=self._info.owner,
            dependencies=self._info.dependencies.copy(),
            description=self._info.description,
            registered_count=self._info.registered_count,
        )

    # ---------- Optional lifecycle hook ----------

    def load(self) -> None:
        """
        Hook for subclasses to load initial data.
        Called by RegistryManager during initialisation.
        """
        pass
