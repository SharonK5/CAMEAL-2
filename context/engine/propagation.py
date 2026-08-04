"""
CAMEAL Context Propagation Engine

Responsible for controlled propagation of context
between related CAMEAL objects.
"""


class ContextPropagationEngine:

    def __init__(
        self,
        relationship_registry,
        propagation_rules,
        confidence_engine,
        provenance_tracker
    ):
        self.relationship_registry = relationship_registry
        self.propagation_rules = propagation_rules
        self.confidence_engine = confidence_engine
        self.provenance_tracker = provenance_tracker


    def propagate(
        self,
        source_object,
        target_objects
    ):
        """
        Propagate valid context from source
        to connected objects.
        """

        results = []

        for target in target_objects:

            relationship = (
                self.relationship_registry
                .get_relationship(
                    source_object,
                    target
                )
            )

            if self.is_allowed(relationship):

                context = self.extract_propagatable_context(
                    source_object,
                    relationship
                )

                updated = self.apply_context(
                    target,
                    context
                )

                self.provenance_tracker.record(
                    source=source_object,
                    target=target,
                    context=context
                )

                results.append(updated)

        return results
