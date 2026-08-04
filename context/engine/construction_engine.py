# ... existing imports ...
from context.confidence import ConfidenceAggregator
from context.confidence.scorer_registry import ScorerRegistry
from context.governance.policy_engine import PolicyEngine


class ContextConstructionEngine:
    def __init__(self, registry=None, ontology=None):
        self.registry = registry
        self.ontology = ontology

        # Instantiate governance and confidence components
        self.policy_engine = PolicyEngine()
        self.scorer_registry = ScorerRegistry()

        # Optionally, you could register additional scorers here
        # self.scorer_registry.register("temporal", TemporalScorer)
        # ...

        self._confidence_engine = ConfidenceAggregator(
            policy_engine=self.policy_engine,
            scorer_registry=self.scorer_registry,
            registry=self.registry,
        )

    # ... rest of the class ...
