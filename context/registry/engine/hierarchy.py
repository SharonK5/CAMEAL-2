"""
context/registry/engine/hierarchy.py

CAMEAL Registry Hierarchy Manager

Responsibilities
----------------
- Parent-child traversal
- Ancestor discovery
- Descendant discovery
- Relationship validation
- Hierarchical path generation
"""

from __future__ import annotations

from typing import Dict, List, Optional


class HierarchyManager:
    """
    Manages hierarchical relationships inside CAMEAL registries.
    """

    def __init__(self, registry_index):

        self.index = registry_index

    # ---------------------------------------------------------
    # Parent lookup
    # ---------------------------------------------------------

    def parent(
        self,
        dimension: str,
        value: str
    ) -> Optional[str]:
        """
        Return immediate parent of an entity.
        """

        metadata = self.index.metadata(
            dimension,
            value
        )

        if not metadata:
            return None

        return metadata.get("parent")


    # ---------------------------------------------------------
    # Children lookup
    # ---------------------------------------------------------

    def children(
        self,
        dimension: str,
        value: str
    ) -> List[str]:
        """
        Return immediate children.
        """

        children = []

        entries = self.index.entries(
            dimension
        )

        for name, metadata in entries.items():

            if metadata.get("parent") == value:

                children.append(name)

        return children


    # ---------------------------------------------------------
    # Ancestors
    # ---------------------------------------------------------

    def ancestors(
        self,
        dimension: str,
        value: str
    ) -> List[str]:
        """
        Return complete parent chain.

        Example:

        Ward
          |
        Sub-county
          |
        County
          |
        Country

        Returns:

        [
          Sub-county,
          County,
          Country
        ]
        """

        result = []

        current = value

        while True:

            parent = self.parent(
                dimension,
                current
            )

            if parent is None:
                break

            result.append(parent)

            current = parent

        return result


    # ---------------------------------------------------------
    # Descendants
    # ---------------------------------------------------------

    def descendants(
        self,
        dimension: str,
        value: str
    ) -> List[str]:
        """
        Return all children recursively.
        """

        results = []

        direct_children = self.children(
            dimension,
            value
        )

        for child in direct_children:

            results.append(child)

            results.extend(
                self.descendants(
                    dimension,
                    child
                )
            )

        return results


    # ---------------------------------------------------------
    # Full hierarchy path
    # ---------------------------------------------------------

    def path(
        self,
        dimension: str,
        value: str
    ) -> List[str]:
        """
        Generate hierarchy path.

        Example:

        [
          Kenya,
          Kakamega County,
          Lugari Sub-county,
          Lumakanda Ward
        ]
        """

        ancestors = self.ancestors(
            dimension,
            value
        )

        return list(reversed(ancestors)) + [value]


    # ---------------------------------------------------------
    # Relationship validation
    # ---------------------------------------------------------

    def validate_relationships(
        self,
        dimension: str
    ) -> Dict:
        """
        Detect broken hierarchy references.
        """

        errors = []

        entries = self.index.entries(
            dimension
        )

        for name, metadata in entries.items():

            parent = metadata.get("parent")

            if parent and parent not in entries:

                errors.append(
                    {
                        "entity": name,
                        "missing_parent": parent
                    }
                )

        return {
            "valid": len(errors) == 0,
            "errors": errors
        }


    # ---------------------------------------------------------
    # Lowest common ancestor
    # ---------------------------------------------------------

    def common_ancestor(
        self,
        dimension: str,
        entity_a: str,
        entity_b: str
    ) -> Optional[str]:
        """
        Find nearest shared parent.
        """

        ancestors_a = [
            entity_a
        ] + self.ancestors(
            dimension,
            entity_a
        )

        ancestors_b = [
            entity_b
        ] + self.ancestors(
            dimension,
            entity_b
        )

        for item in ancestors_a:

            if item in ancestors_b:

                return item

        return None
