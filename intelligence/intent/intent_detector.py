"""
Intent Detector.

Coordinates intent understanding.
"""

from .intent_schema import IntentResult


class IntentDetector:


    def __init__(
        self,
        classifier,
        resolver,
        confidence_engine,
        registry,
    ):

        self.classifier = classifier

        self.resolver = resolver

        self.confidence = confidence_engine

        self.registry = registry



    def detect(
        self,
        query: str,
    ) -> IntentResult:


        classification = (
            self.classifier.classify(
                query
            )
        )


        resolved = (
            self.resolver.resolve(
                [classification]
            )
        )


        score = (
            self.confidence.score(
                classification,
                resolved,
            )
        )


        definition = (
            self.registry.get(
                resolved["intent_type"]
            )
            if resolved
            else {}
        )


        return IntentResult.create(

            intent_type=
            resolved["intent_type"],

            domain=
            resolved["domain"],

            confidence=score,

            workflow=
            definition.get(
                "workflow",
                []
            ),

        )
