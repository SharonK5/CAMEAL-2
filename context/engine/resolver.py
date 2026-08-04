"""
CAMEAL Context Resolution Engine

Responsible for resolving complete context envelopes
for assets, evidence objects, knowledge objects,
queries, and decisions.

Resolution pipeline:

Input Object
    |
    v
Extraction
    |
Normalization
    |
Matching
    |
Enrichment
    |
Inference
    |
Conflict Resolution
    |
Validation
    |
Scoring
    |
Resolved Context
"""

from datetime import datetime, timezone
from uuid import uuid4

from .extraction import ContextExtractor
from .normalization import ContextNormalizer
from .matching import ContextMatcher
from .enrichment import ContextEnricher
from .inference import ContextInferenceEngine
from .conflict_resolution import ContextConflictResolver
from .validation import ContextValidator
from .scoring import ContextScorer


class ContextResolver:
    """
    Main Context Registry resolution service.

    Converts incomplete metadata into a validated
    CAMEAL context envelope.
    """

    def __init__(
        self,
        extractor=None,
        normalizer=None,
        matcher=None,
        enricher=None,
        inference=None,
        conflict_resolver=None,
        validator=None,
        scorer=None,
    ):

        self.extractor = extractor or ContextExtractor()
        self.normalizer = normalizer or ContextNormalizer()
        self.matcher = matcher or ContextMatcher()
        self.enricher = enricher or ContextEnricher()
        self.inference = inference or ContextInferenceEngine()
        self.conflict_resolver = (
            conflict_resolver or ContextConflictResolver()
        )
        self.validator = validator or ContextValidator()
        self.scorer = scorer or ContextScorer()


    def resolve(
        self,
        obj,
        object_type="asset",
        existing_context=None,
        source=None
    ):
        """
        Resolve complete context for an object.

        Parameters
        ----------
        obj:
            Asset, document, dataset, query, evidence, etc.

        object_type:
            Type of object being contextualized.

        existing_context:
            Previously resolved context.

        source:
            Origin of context information.

        Returns
        -------
        dict:
            Resolved CAMEAL context envelope.
        """

        context_id = str(uuid4())

        # 1. Extract context signals
        extracted = self.extractor.extract(
            obj
        )


        # 2. Normalize values
        normalized = self.normalizer.normalize(
            extracted
        )


        # 3. Identify applicable context dimensions
        matched_dimensions = self.matcher.match(
            obj_type=object_type,
            context=normalized
        )


        # 4. Enrich missing context
        enriched = self.enricher.enrich(
            normalized,
            matched_dimensions
        )


        # 5. Infer implicit relationships
        inferred = self.inference.apply(
            enriched
        )


        # 6. Resolve conflicts
        resolved = self.conflict_resolver.resolve(
            inferred
        )


        # 7. Validate against registry
        validation = self.validator.validate(
            resolved
        )


        # 8. Score context quality
        score = self.scorer.calculate(
            resolved,
            validation
        )


        return {
            "context_id": context_id,

            "object_type": object_type,

            "context": resolved,

            "validation": validation,

            "quality_score": score,

            "provenance": {
                "source": source,
                "resolved_at": datetime.now(
                    timezone.utc
                ).isoformat()
            },

            "version": "1.0.0"
        }


    def resolve_batch(
        self,
        objects,
        object_type="asset"
    ):
        """
        Resolve context for multiple objects.
        """

        return [
            self.resolve(
                obj,
                object_type
            )
            for obj in objects
        ]
