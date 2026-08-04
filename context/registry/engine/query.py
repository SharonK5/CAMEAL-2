"""
context/registry/engine/query.py

Registry Query Service

Provides read-only search and retrieval
operations over the RegistryIndex.

Responsibilities
----------------
✓ Search registry entries
✓ Filter by metadata
✓ Retrieve entries
✓ List dimensions
✓ Browse registry contents
✓ Support structured queries
"""

from typing import Dict, Any, List, Optional


class RegistryQuery:
    """
    Query interface for the CAMEAL Registry Engine.
    """

    def __init__(self, index):
        """
        Parameters
        ----------
        index:
            RegistryIndex instance
        """

        self.index = index

    # ---------------------------------------------------------
    # Basic retrieval
    # ---------------------------------------------------------

    def get(
        self,
        dimension: str,
        name: str
    ) -> Optional[Dict[str, Any]]:
        """
        Retrieve a registry entry.

        Example:
            get(
                "spatial",
                "Kakamega County"
            )
        """

        return self.index.metadata(
            dimension,
            name
        )


    # ---------------------------------------------------------
    # Dimension discovery
    # ---------------------------------------------------------

    def dimensions(self) -> List[str]:
        """
        Return available registry dimensions.
        """

        return self.index.dimensions()


    # ---------------------------------------------------------
    # List all entries
    # ---------------------------------------------------------

    def list(
        self,
        dimension: str,
        active_only: bool = False
    ) -> List[str]:
        """
        List registry entities.

        Example:

        [
            "Kenya",
            "Uganda",
            "Tanzania"
        ]
        """

        entries = self.index.entries(
            dimension
        )

        if not active_only:
            return entries


        active = []

        for entry in entries:

            metadata = self.index.metadata(
                dimension,
                entry
            )

            if metadata.get(
                "active",
                True
            ):
                active.append(entry)


        return active


    # ---------------------------------------------------------
    # Text search
    # ---------------------------------------------------------

    def search(
        self,
        dimension: str,
        text: str,
        limit: int = 20
    ) -> List[Dict[str, Any]]:
        """
        Search registry names,
        aliases and descriptions.

        Example:

        search(
            "institutional",
            "health"
        )
        """

        results = []

        entries = self.index.entries(
            dimension
        )


        query = text.lower()


        for entry in entries:

            metadata = self.index.metadata(
                dimension,
                entry
            )


            searchable = " ".join(
                [
                    entry,

                    " ".join(
                        metadata.get(
                            "aliases",
                            []
                        )
                    ),

                    metadata.get(
                        "description",
                        ""
                    )
                ]
            ).lower()


            if query in searchable:

                results.append(
                    {
                        "name": entry,
                        "metadata": metadata
                    }
                )


            if len(results) >= limit:
                break


        return results


    # ---------------------------------------------------------
    # Metadata filtering
    # ---------------------------------------------------------

    def filter(
        self,
        dimension: str,
        criteria: Dict[str, Any]
    ) -> List[Dict[str, Any]]:
        """
        Filter entries by metadata.

        Example:

        {
            "type": "County",
            "country": "Kenya"
        }

        """

        results = []

        for entry in self.index.entries(dimension):

            metadata = self.index.metadata(
                dimension,
                entry
            )

            matched = True


            for key, value in criteria.items():

                if metadata.get(key) != value:

                    matched = False
                    break


            if matched:

                results.append(
                    {
                        "name": entry,
                        "metadata": metadata
                    }
                )


        return results


    # ---------------------------------------------------------
    # Hierarchical queries
    # ---------------------------------------------------------

    def by_parent(
        self,
        dimension: str,
        parent: str
    ) -> List[str]:
        """
        Return children under a parent.

        Example:

        Kenya
          |
          ├── Kakamega
          ├── Nairobi
        """

        results = []

        for entry in self.index.entries(dimension):

            metadata = self.index.metadata(
                dimension,
                entry
            )

            if metadata.get(
                "parent"
            ) == parent:

                results.append(entry)


        return results


    # ---------------------------------------------------------
    # Statistics
    # ---------------------------------------------------------

    def statistics(
        self,
        dimension: str
    ) -> Dict[str, Any]:
        """
        Return registry statistics.
        """

        entries = self.index.entries(
            dimension
        )

        active = 0

        for entry in entries:

            metadata = self.index.metadata(
                dimension,
                entry
            )

            if metadata.get(
                "active",
                True
            ):
                active += 1


        return {
            "dimension": dimension,
            "total_entries": len(entries),
            "active_entries": active,
            "inactive_entries": len(entries) - active
        }
