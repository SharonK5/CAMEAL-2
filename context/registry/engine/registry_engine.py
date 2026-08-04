"""
context/registry/engine/registry_engine.py

Enterprise Registry Engine
"""

from pathlib import Path

from .loader import RegistryLoader
from .cache import RegistryCache
from .index import RegistryIndex
from .resolver import RegistryResolver
from .hierarchy import HierarchyManager
from .query import RegistryQuery
from .version import VersionManager


class RegistryEngine:
    """
    Central entry point for all registry operations.

    Responsibilities
    ----------------
    • Load registry definitions
    • Maintain cache
    • Build indexes
    • Resolve aliases
    • Resolve identifiers
    • Traverse hierarchies
    • Query registry
    • Manage registry versions
    """

    def __init__(self, registry_directory: str | Path):

        self.directory = Path(registry_directory)

        self.loader = RegistryLoader(self.directory)

        registries = self.loader.load()

        self.cache = RegistryCache(registries)

        self.index = RegistryIndex(self.cache)

        self.index.build()

        self.resolver = RegistryResolver(self.index)

        self.hierarchy = HierarchyManager(self.index)

        self.query = RegistryQuery(self.index)

        self.version = VersionManager(self.cache)

    # ----------------------------------------------------

    def exists(self, dimension: str, value: str) -> bool:
        return self.resolver.resolve(dimension, value) is not None

    # ----------------------------------------------------

    def resolve(self, dimension: str, value: str):
        return self.resolver.resolve(dimension, value)

    # ----------------------------------------------------

    def metadata(self, dimension: str, value: str):

        canonical = self.resolve(dimension, value)

        if canonical is None:
            return None

        return self.index.metadata(dimension, canonical)

    # ----------------------------------------------------

    def children(self, dimension, value):
        return self.hierarchy.children(dimension, value)

    # ----------------------------------------------------

    def parent(self, dimension, value):
        return self.hierarchy.parent(dimension, value)

    # ----------------------------------------------------

    def search(self, dimension, text):
        return self.query.search(dimension, text)

    # ----------------------------------------------------

    def versions(self):
        return self.version.versions()
