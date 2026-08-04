"""
context/registry/engine/cache.py

Registry Cache Layer

Responsibilities
----------------
- Store loaded registry definitions
- Provide fast read access
- Maintain cache metadata
- Support refresh operations
- Protect registry state from accidental mutation
"""

from __future__ import annotations

from copy import deepcopy
from datetime import datetime, timezone
from typing import Dict, Any


class RegistryCache:
    """
    In-memory cache for CAMEAL registries.

    Example:

        cache = RegistryCache(registries)

        spatial = cache.get("spatial")

    """

    def __init__(
        self,
        registries: Dict[str, Dict[str, Any]] | None = None
    ):

        self._registries = {}

        self._metadata = {
            "loaded_at": None,
            "registry_count": 0,
            "version": None,
        }

        if registries:
            self.load(registries)


    # ---------------------------------------------------------
    # Loading
    # ---------------------------------------------------------

    def load(
        self,
        registries: Dict[str, Dict[str, Any]]
    ):
        """
        Load registry definitions into cache.
        """

        self._registries = deepcopy(registries)

        self._metadata.update(
            {
                "loaded_at": datetime.now(
                    timezone.utc
                ).isoformat(),

                "registry_count": len(
                    registries
                ),
            }
        )

        self._detect_version()


    # ---------------------------------------------------------
    # Retrieval
    # ---------------------------------------------------------

    def get(
        self,
        dimension: str
    ):
        """
        Retrieve a registry by dimension.

        Returns:
            Registry dictionary or None
        """

        registry = self._registries.get(
            dimension
        )

        if registry is None:
            return None

        return deepcopy(registry)


    def all(self):
        """
        Return complete registry snapshot.
        """

        return deepcopy(
            self._registries
        )


    # ---------------------------------------------------------
    # Registry management
    # ---------------------------------------------------------

    def exists(
        self,
        dimension: str
    ) -> bool:

        return dimension in self._registries


    def dimensions(self):
        """
        Return available registry dimensions.
        """

        return list(
            self._registries.keys()
        )


    def count(self):

        return len(
            self._registries
        )


    # ---------------------------------------------------------
    # Refresh
    # ---------------------------------------------------------

    def refresh(
        self,
        registries: Dict[str, Dict[str, Any]]
    ):
        """
        Replace cache contents.

        Used for:
        - Registry updates
        - Version migrations
        - Hot reload
        """

        self.clear()

        self.load(
            registries
        )


    def clear(self):
        """
        Empty cache.
        """

        self._registries.clear()

        self._metadata = {
            "loaded_at": None,
            "registry_count": 0,
            "version": None,
        }


    # ---------------------------------------------------------
    # Metadata
    # ---------------------------------------------------------

    def metadata(self):

        return deepcopy(
            self._metadata
        )


    def _detect_version(self):

        versions = []

        for registry in self._registries.values():

            version = registry.get(
                "version"
            )

            if version:
                versions.append(
                    version
                )

        if versions:

            unique = set(
                versions
            )

            if len(unique) == 1:
                self._metadata["version"] = versions[0]

            else:
                self._metadata["version"] = (
                    "mixed"
                )


    # ---------------------------------------------------------
    # Validation helpers
    # ---------------------------------------------------------

    def validate_dimension(
        self,
        dimension: str
    ) -> bool:
        """
        Check registry structure exists.
        """

        registry = self.get(
            dimension
        )

        if registry is None:
            return False


        return isinstance(
            registry,
            dict
        )


    # ---------------------------------------------------------
    # Debugging
    # ---------------------------------------------------------

    def summary(self):

        return {
            "dimensions": self.dimensions(),

            "count": self.count(),

            "metadata": self.metadata()
        }
