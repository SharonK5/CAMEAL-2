"""
CAMEAL Context Confidence Aggregator

Calculates explainable confidence scores across CAMEAL context dimensions.

Design principles:
- Missing dimensions are NOT failures; they are "not assessed".
- Confidence must be traceable.
- Lifecycle stage determines acceptance threshold.
- Inferred knowledge must carry provenance.
- All dimension‑specific logic is delegated to pluggable scorers.
- Policy values are obtained exclusively from the Governance subsystem.
"""

from typing import Dict, Any, Optional, List, Protocol
from dataclasses import dataclass
from abc import ABC, abstractmethod


# ============================================================================
# Policy & Scorer Interfaces (defined in other modules, shown here for clarity)
# ============================================================================

@dataclass
class ConfidencePolicy:
    """Structured confidence policy loaded from governance/policies/confidence.yaml."""
    dimension_weights: Dict[str, float]
    stage_thresholds: Dict[str, float]
    confidence_bands: Dict[str, float]
    formula_coefficients: Dict[str, float]   # for internal dimension fusion
    default_confidence: float
    max_hierarchy_depth: int
    version: str
    checksum: str
    profiles: Optional[Dict[str, Dict[str, float]]] = None  # e.g., agriculture, finance


class PolicyEngine(Protocol):
    """Governance subsystem interface for retrieving policies."""
    def get_confidence_policy(self, profile: Optional[str] = None) -> ConfidencePolicy:
        """Return the current confidence policy, optionally using a named profile."""
        ...


class DimensionScorer(ABC):
    """Base class for all dimension‑specific scorers."""
    @abstractmethod
    def score(
        self,
        context: Dict[str, Any],
        inference_trace: List[Dict[str, Any]],
        policy: ConfidencePolicy,
        registry: Any = None,
    ) -> tuple[float, List[Dict[str, Any]]]:
        """
        Compute a score (0–1) and a trace (list of factor dicts) for this dimension.
        The policy and registry are provided to allow the scorer to adapt its behaviour.
        """
        ...


class ScorerRegistry(Protocol):
    """Registry that returns a scorer for a given dimension name."""
    def get_scorer(self, dimension: str) -> Optional[DimensionScorer]:
        ...


# ============================================================================
# The Aggregator (now a pure orchestrator)
# ============================================================================

class ConfidenceAggregator:
    """
    Orchestrates confidence computation by:
    1. Fetching the current policy (including weights, thresholds, bands) from the PolicyEngine.
    2. Iterating over dimensions, delegating scoring to the ScorerRegistry.
    3. Aggregating results with policy‑defined weights.
    4. Producing a fully traceable, auditable confidence result.
    """

    def __init__(
        self,
        policy_engine: PolicyEngine,
        scorer_registry: ScorerRegistry,
        registry=None,  # optional shared registry for hierarchy, etc.
        version: str = "1.0.0",   # aggregator version
    ):
        self.policy_engine = policy_engine
        self.scorer_registry = scorer_registry
        self.registry = registry
        self.version = version

    def compute(
        self,
        context: Dict[str, Any],
        inference_trace: Optional[List[Dict[str, Any]]] = None,
        profile: Optional[str] = None,   # e.g., "agriculture", "finance"
    ) -> Dict[str, Any]:
        """
        Compute overall confidence.

        Args:
            context: The full context dictionary.
            inference_trace: List of inference steps (if any) for provenance.
            profile: Optional named profile to override dimension weights.

        Returns:
            Dictionary with overall score, status, thresholds, per‑dimension scores,
            traces, coverage, and full provenance.
        """
        inference_trace = inference_trace or []

        # 1. Get the current policy
        policy = self.policy_engine.get_confidence_policy(profile)

        # 2. Extract values
        weights = policy.dimension_weights
        threshold = policy.stage_thresholds.get(context.get("context_stage", "raw"), 0.85)

        dimension_scores = {}
        dimension_status = {}
        dimension_traces = {}

        weighted_sum = 0.0
        weight_total = 0.0
        assessed = 0

        # 3. Score each dimension
        for dimension, weight in weights.items():
            value = context.get(dimension)

            if not value:
                dimension_scores[dimension] = None
                dimension_status[dimension] = "not_assessed"
                dimension_traces[dimension] = None
                continue

            scorer = self.scorer_registry.get_scorer(dimension)
            if scorer is None:
                # Fallback: use a simple scorer that just reads declared confidence
                # (this should never happen if the registry is complete)
                score = context.get(dimension, {}).get("confidence", policy.default_confidence)
                trace = [{"factor": "fallback_declared_confidence", "score": score}]
            else:
                score, trace = scorer.score(
                    context,
                    inference_trace,
                    policy,
                    self.registry
                )

            dimension_scores[dimension] = score
            dimension_status[dimension] = "assessed"
            dimension_traces[dimension] = trace

            weighted_sum += score * weight
            weight_total += weight
            assessed += 1

        # 4. Compute overall
        if weight_total == 0:
            overall = None
            status = "INSUFFICIENT_DATA"
        else:
            overall = round(weighted_sum / weight_total, 3)
            # Use confidence bands from policy
            bands = policy.confidence_bands
            if overall >= bands.get("HIGH", 0.85):
                status = "HIGH"
            elif overall >= bands.get("MEDIUM", 0.70):
                status = "MEDIUM"
            else:
                status = "LOW"

        # 5. Build result with full provenance
        return {
            "overall": overall,
            "status": status,
            "threshold": threshold,
            "meets_threshold": overall is not None and overall >= threshold,
            "dimensions": dimension_scores,
            "dimension_status": dimension_status,
            "dimension_traces": dimension_traces,
            "coverage": {
                "assessed_dimensions": assessed,
                "total_dimensions": len(weights),
                "missing_dimensions": len(weights) - assessed,
            },
            "method": "weighted_dimension_average",
            "lifecycle_stage": context.get("context_stage", "raw"),
            "confidence_provenance": {
                "engine": self.__class__.__name__,
                "engine_version": self.version,
                "policy_version": policy.version,
                "policy_checksum": policy.checksum,
                "profile_used": profile,
                # optional: registry/ontology versions could be added here if available
            },
        }
