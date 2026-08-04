"""
CAMEAL Confidence Engine

Coordinates all confidence evaluators and produces a unified
Evidence Trust assessment.

Responsibilities
----------------
- Execute all confidence evaluators
- Aggregate confidence scores
- Produce explainable trust results
- Apply configurable weights
- Determine trust level

This module does NOT implement individual confidence algorithms.
"""

from typing import Any, Dict

from .source_confidence import SourceConfidence
from .method_confidence import MethodConfidence
from .context_confidence import ContextConfidence
from .temporal_confidence import TemporalConfidence
from .verification_confidence import VerificationConfidence
from .governance_confidence import GovernanceConfidence
from .analytical_confidence import AnalyticalConfidence

from .confidence_weights import ConfidenceWeights
from .aggregation import ConfidenceAggregator
from .evidence_trust import EvidenceTrust
from .confidence_explainer import ConfidenceExplainer


class ConfidenceEngine:
    """
    Main orchestration engine for evidence confidence.
    """

    def __init__(
        self,
        weights: ConfidenceWeights | None = None
    ):

        self.weights = weights or ConfidenceWeights()

        self.evaluators = {
            "source": SourceConfidence(),
            "method": MethodConfidence(),
            "context": ContextConfidence(),
            "temporal": TemporalConfidence(),
            "verification": VerificationConfidence(),
            "governance": GovernanceConfidence(),
            "analytical": AnalyticalConfidence(),
        }

        self.aggregator = ConfidenceAggregator(
            self.weights
        )

        self.explainer = ConfidenceExplainer()

    def evaluate(
        self,
        evidence: Dict[str, Any]
    ) -> EvidenceTrust:
        """
        Evaluate evidence trust.

        Parameters
        ----------
        evidence
            Evidence object.

        Returns
        -------
        EvidenceTrust
        """

        scores = {}

        explanations = {}

        for name, evaluator in self.evaluators.items():

            result = evaluator.evaluate(evidence)

            scores[name] = result.score

            explanations[name] = result.explanation

        overall = self.aggregator.aggregate(
            scores
        )

        trust = EvidenceTrust(
            overall=overall,
            dimensions=scores,
            explanation=self.explainer.build(
                overall,
                scores,
                explanations,
            ),
        )

        return trust
