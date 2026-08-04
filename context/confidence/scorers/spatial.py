"""
Spatial dimension scorer.
"""

from typing import Dict, Any, List, Tuple

from .base import DimensionScorer
from ..models import ConfidencePolicy


class SpatialScorer(DimensionScorer):
    """Computes confidence for the spatial dimension."""

    def score(
        self,
        context: Dict[str, Any],
        inference_trace: List[Dict[str, Any]],
        policy: ConfidencePolicy,
        registry=None,
    ) -> Tuple[float, List[Dict[str, Any]]]:
        spatial = context.get("spatial", {})
        trace = []

        # 1. Registry verification
        registry_verified = 1.0 if spatial else 0.0
        trace.append({
            "factor": "registry_verified",
            "score": registry_verified,
            "reason": "spatial entities supplied and resolved"
        })

        # 2. Hierarchy completeness
        hierarchy = ["country", "region", "county", "sub_county"]
        present = [level for level in hierarchy if level in spatial]
        depth = policy.max_hierarchy_depth
        if registry and hasattr(registry, 'get_max_depth'):
            depth = registry.get_max_depth('spatial') or depth
        hierarchy_score = min(len(present) / depth, 1.0)
        trace.append({
            "factor": "hierarchy_complete",
            "score": hierarchy_score,
            "levels": present
        })

        # 3. Inference reliability
        spatial_trace = [item for item in inference_trace if item.get("dimension") == "spatial"]
        if spatial_trace:
            inference_score = sum(item.get("confidence", 0.0) for item in spatial_trace) / len(spatial_trace)
        else:
            inference_score = 0.5  # could be made configurable
        trace.append({
            "factor": "inference_trace",
            "score": round(inference_score, 3)
        })

        # 4. Conflict check
        conflicts = spatial.get("_conflicts", [])
        conflict_score = 0.0 if conflicts else 1.0
        trace.append({
            "factor": "conflict_free",
            "score": conflict_score
        })

        # Weighted sum using coefficients from policy
        coeff = policy.formula_coefficients
        score = round(
            registry_verified * coeff.get("registry_verified", 0.35) +
            hierarchy_score * coeff.get("hierarchy", 0.30) +
            inference_score * coeff.get("inference", 0.25) +
            conflict_score * coeff.get("conflict", 0.10),
            3
        )

        return score, trace
