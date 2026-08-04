"""
CAMEAL Context Aggregation Engine

Combines context fragments from multiple sources
into a unified context candidate.
"""

from datetime import datetime, timezone


class ContextAggregator:

    def __init__(self, source_priority=None):
        self.source_priority = source_priority or {
            "registry": 100,
            "government": 90,
            "institutional": 80,
            "knowledge_repository": 70,
            "catalog": 60,
            "asset_metadata": 50,
            "user_input": 40,
            "inferred": 30
        }


    def aggregate(self, context_fragments):
        """
        Combine multiple context fragments.

        Args:
            context_fragments:
                List of context objects

        Returns:
            Aggregated context candidate
        """

        aggregated = {
            "context": {},
            "sources": [],
            "conflicts": [],
            "missing_dimensions": [],
            "created_at": datetime.now(timezone.utc).isoformat()
        }


        for fragment in context_fragments:

            self._merge_context(
                aggregated["context"],
                fragment.get("context", {})
            )

            aggregated["sources"].append(
                fragment.get("source")
            )


        aggregated["missing_dimensions"] = (
            self.detect_missing_dimensions(
                aggregated["context"]
            )
        )

        return aggregated


    def _merge_context(self, target, incoming):
        """
        Merge compatible context values.
        """

        for dimension, values in incoming.items():

            if dimension not in target:
                target[dimension] = values

            else:
                target[dimension] = self._merge_values(
                    target[dimension],
                    values
                )


    def _merge_values(self, existing, incoming):
        """
        Combine values while preserving differences.
        """

        if existing == incoming:
            return existing


        if not isinstance(existing, list):
            existing = [existing]

        if isinstance(incoming, list):
            existing.extend(incoming)

        else:
            existing.append(incoming)

        return list(set(existing))


    def detect_missing_dimensions(self, context):
        """
        Identify missing mandatory CAMEAL dimensions.
        """

        required = [
            "spatial",
            "temporal",
            "jurisdictional",
            "institutional",
            "operational"
        ]

        return [
            dimension
            for dimension in required
            if dimension not in context
        ]


    def rank_sources(self, sources):
        """
        Rank context sources by authority.
        """

        return sorted(
            sources,
            key=lambda x:
            self.source_priority.get(
                x.get("type"),
                0
            ),
            reverse=True
        )
