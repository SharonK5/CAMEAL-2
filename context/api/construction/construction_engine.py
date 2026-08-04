"""
Context Construction Engine.

Responsible for orchestrating context creation.

It does NOT:
- store contexts
- make governance decisions
- contain domain rules
"""

from typing import Any, Dict

from ..models.context import GovernanceContext


class ConstructionEngine:
    """
    Builds governed context objects.

    Pipeline:

    Evidence
        |
        v
    Normalization
        |
        v
    Resolution
        |
        v
    Enrichment
        |
        v
    Validation
        |
        v
    GovernanceContext
    """


    def __init__(
        self,
        normalizer=None,
        resolver=None,
        validator=None,
        provenance_builder=None,
    ):

        self.normalizer = normalizer
        self.resolver = resolver
        self.validator = validator
        self.provenance_builder = provenance_builder



    def build(
        self,
        evidence,
        metadata: Dict[str, Any] | None = None,
    ) -> GovernanceContext:
        """
        Construct context from evidence.
        """


        normalized = evidence


        if self.normalizer:
            normalized = self.normalizer.normalize(
                evidence
            )


        resolved = normalized


        if self.resolver:
            resolved = self.resolver.resolve(
                normalized
            )


        if self.validator:

            self.validator.validate(
                resolved
            )


        provenance = {}

        if self.provenance_builder:

            provenance = (
                self.provenance_builder.build(
                    evidence
                )
            )


        context = GovernanceContext.create(

            dimensions=resolved,

            evidence_refs=self._extract_refs(
                evidence
            ),

            metadata=metadata,

            provenance=provenance,
        )


        return context



    def validate(
        self,
        context: GovernanceContext,
    ) -> bool:
        """
        Validate context integrity.
        """

        if self.validator:
            return self.validator.validate(
                context
            )

        return True



    @staticmethod
    def _extract_refs(
        evidence,
    ):

        if isinstance(evidence, list):

            return [
                getattr(
                    item,
                    "id",
                    str(index)
                )

                for index, item
                in enumerate(evidence)
            ]

        return []
