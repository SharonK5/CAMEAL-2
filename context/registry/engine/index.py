"""
context/registry/engine/index.py

CAMEAL Registry Index

Builds optimized lookup structures from registry definitions.

Indexes:
---------
1. Canonical names
2. Aliases
3. Identifiers
4. Parent relationships
5. Child relationships
6. Metadata lookup
"""

from collections import defaultdict
from typing import Dict, Any


class RegistryIndex:
    """
    Creates searchable indexes from registry data.

    Input:
        RegistryCache

    Output:
        Fast lookup structures
    """

    def __init__(self, cache):

        self.cache = cache

        # dimension -> canonical entities
        self.entities = defaultdict(dict)

        # dimension -> alias -> canonical name
        self.alias_index = defaultdict(dict)

        # dimension -> identifier -> canonical name
        self.identifier_index = defaultdict(dict)

        # dimension -> child -> parent
        self.parent_index = defaultdict(dict)

        # dimension -> parent -> children
        self.children_index = defaultdict(
            lambda: defaultdict(list)
        )

        # dimension -> canonical -> metadata
        self.metadata_index = defaultdict(dict)


    # ---------------------------------------------------------
    # Build indexes
    # ---------------------------------------------------------

    def build(self):

        registries = self.cache.all()

        for dimension, registry in registries.items():

            self._index_dimension(
                dimension,
                registry
            )


    # ---------------------------------------------------------
    # Dimension indexing
    # ---------------------------------------------------------

    def _index_dimension(
        self,
        dimension: str,
        registry: Dict[str, Any]
    ):

        entries = registry.get(
            "registry",
            {}
        )

        for canonical, metadata in entries.items():

            self.entities[dimension][canonical] = metadata

            self.metadata_index[dimension][canonical] = metadata


            # -------------------------
            # Alias index
            # -------------------------

            aliases = metadata.get(
                "aliases",
                []
            )

            for alias in aliases:

                normalized = self._normalize(alias)

                self.alias_index[dimension][normalized] = canonical


            # -------------------------
            # Identifier index
            # -------------------------

            identifiers = metadata.get(
                "identifiers",
                {}
            )

            for key, value in identifiers.items():

                identifier_key = (
                    f"{key}:{value}"
                )

                self.identifier_index[dimension][
                    identifier_key
                ] = canonical


            # -------------------------
            # Hierarchy index
            # -------------------------

            parent = metadata.get(
                "parent"
            )

            if parent:

                self.parent_index[dimension][
                    canonical
                ] = parent


                self.children_index[dimension][
                    parent
                ].append(
                    canonical
                )


    # ---------------------------------------------------------
    # Entity lookup
    # ---------------------------------------------------------

    def contains(
        self,
        dimension,
        entity
    ):

        return (
            entity in
            self.entities.get(
                dimension,
                {}
            )
        )


    # ---------------------------------------------------------
    # Alias lookup
    # ---------------------------------------------------------

    def lookup_alias(
        self,
        dimension,
        alias
    ):

        return self.alias_index.get(
            dimension,
            {}
        ).get(
            self._normalize(alias)
        )


    # ---------------------------------------------------------
    # Identifier lookup
    # ---------------------------------------------------------

    def lookup_identifier(
        self,
        dimension,
        identifier_type,
        value
    ):

        key = (
            f"{identifier_type}:{value}"
        )

        return self.identifier_index.get(
            dimension,
            {}
        ).get(key)


    # ---------------------------------------------------------
    # Metadata retrieval
    # ---------------------------------------------------------

    def metadata(
        self,
        dimension,
        canonical
    ):

        return self.metadata_index.get(
            dimension,
            {}
        ).get(
            canonical
        )


    # ---------------------------------------------------------
    # Hierarchy
    # ---------------------------------------------------------

    def parent(
        self,
        dimension,
        entity
    ):

        return self.parent_index.get(
            dimension,
            {}
        ).get(
            entity
        )


    def children(
        self,
        dimension,
        entity
    ):

        return self.children_index.get(
            dimension,
            {}
        ).get(
            entity,
            []
        )


    # ---------------------------------------------------------
    # Utility
    # ---------------------------------------------------------

    def dimensions(self):

        return list(
            self.entities.keys()
        )


    def size(self):

        return {
            dimension: len(entries)
            for dimension, entries
            in self.entities.items()
        }


    def _normalize(self, value):

        if not isinstance(value, str):
            return value

        return (
            value
            .strip()
            .lower()
            .replace("_", " ")
        )
