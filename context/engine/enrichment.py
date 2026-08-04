"""
CAMEAL Context Enrichment Engine

Purpose:
    Enrich incomplete context objects using trusted sources,
    registries, knowledge objects, and contextual signals.

Responsibilities:
    - Detect missing context dimensions
    - Retrieve enrichment candidates
    - Validate candidate context
    - Attach provenance
    - Calculate enrichment confidence
    - Preserve original context
"""

from datetime import datetime, timezone
from typing import Dict, List, Any


class ContextEnrichmentEngine:
    """
    Adds missing context information without modifying
    authoritative existing context.
    """

    def __init__(
        self,
        registry,
        source_adapter=None,
        catalog_adapter=None,
        asset_adapter=None,
        knowledge_adapter=None,
        validator=None,
        scorer=None
    ):

        self.registry = registry
        self.source_adapter = source_adapter
        self.catalog_adapter = catalog_adapter
        self.asset_adapter = asset_adapter
        self.knowledge_adapter = knowledge_adapter

        self.validator = validator
        self.scorer = scorer


    def enrich(
        self,
        context: Dict[str, Any],
        object_metadata: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        Main enrichment workflow.
        """

        missing = self.detect_missing_dimensions(context)

        enriched_context = context.copy()

        for dimension in missing:

            candidates = self.find_candidates(
                dimension,
                object_metadata
            )

            best_candidate = self.select_candidate(
                candidates
            )

            if best_candidate:

                enriched_context = self.attach_context(
                    enriched_context,
                    dimension,
                    best_candidate
                )

        return self.finalize(
            context,
            enriched_context
        )


    def detect_missing_dimensions(
        self,
        context: Dict[str, Any]
    ) -> List[str]:
        """
        Identify missing mandatory and optional dimensions.
        """

        required_dimensions = (
            self.registry.get_required_dimensions()
        )

        return [
            dimension
            for dimension in required_dimensions
            if dimension not in context
        ]


    def find_candidates(
        self,
        dimension: str,
        metadata: Dict[str, Any]
    ) -> List[Dict[str, Any]]:
        """
        Search available repositories for context candidates.
        """

        candidates = []

        if self.catalog_adapter:
            candidates.extend(
                self.catalog_adapter.lookup_context(
                    dimension,
                    metadata
                )
            )

        if self.asset_adapter:
            candidates.extend(
                self.asset_adapter.lookup_context(
                    dimension,
                    metadata
                )
            )

        if self.knowledge_adapter:
            candidates.extend(
                self.knowledge_adapter.lookup_context(
                    dimension,
                    metadata
                )
            )

        return candidates


    def select_candidate(
        self,
        candidates: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """
        Select highest confidence candidate.
        """

        if not candidates:
            return None

        return max(
            candidates,
            key=lambda x: x.get(
                "confidence",
                0
            )
        )


    def attach_context(
        self,
        context: Dict[str, Any],
        dimension: str,
        value: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        Attach enriched context with provenance.
        """

        context[dimension] = {

            "value": value["value"],

            "confidence":
                value.get(
                    "confidence",
                    0
                ),

            "provenance": {

                "source":
                    value.get(
                        "source",
                        "unknown"
                    ),

                "timestamp":
                    datetime.now(
                        timezone.utc
                    ).isoformat()

            }
        }

        return context


    def finalize(
        self,
        original: Dict[str, Any],
        enriched: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        Produce enrichment report.
        """

        return {

            "original_context": original,

            "enriched_context": enriched,

            "changes": self.compare(
                original,
                enriched
            ),

            "enrichment_timestamp":
                datetime.now(
                    timezone.utc
                ).isoformat()
        }


    def compare(
        self,
        old: Dict,
        new: Dict
    ) -> List[str]:

        return [
            key
            for key in new
            if key not in old
        ]
