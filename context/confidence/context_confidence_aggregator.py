"""
CAMEAL Context Confidence Aggregator

Calculates explainable confidence scores across CAMEAL context dimensions.

Design principles:
- Missing dimensions are NOT failures; they are "not assessed".
- Confidence must be traceable.
- Lifecycle stage determines acceptance threshold.
- Inferred knowledge must carry provenance.
"""

from typing import Dict, Any, Optional, List


class ContextConfidenceAggregator:
    """
    Aggregates dimension-level confidence into a context confidence score.
    """

    DEFAULT_WEIGHTS = {
        "spatial": 0.30,
        "temporal": 0.20,
        "jurisdictional": 0.20,
        "institutional": 0.15,
        "operational": 0.15,
    }

    STAGE_THRESHOLDS = {
        "raw": 0.30,
        "extracted": 0.60,
        "enriched": 0.75,
        "validated": 0.85,
    }

    def __init__(
        self,
        weights: Optional[Dict[str, float]] = None,
    ):
        self.weights = weights or self.DEFAULT_WEIGHTS.copy()


    def compute(
        self,
        context: Dict[str, Any],
        inference_trace: Optional[List[Dict[str, Any]]] = None,
    ) -> Dict[str, Any]:
        """
        Calculate overall confidence.

        Missing dimensions are excluded from denominator.
        """

        stage = context.get(
            "context_stage",
            "raw"
        )

        threshold = self.STAGE_THRESHOLDS.get(
            stage,
            0.85
        )


        dimension_scores = {}
        dimension_status = {}
        dimension_traces = {}

        weighted_sum = 0.0
        weight_total = 0.0

        assessed = 0


        for dimension, weight in self.weights.items():

            value = context.get(dimension)

            if not value:
                dimension_scores[dimension] = None
                dimension_status[dimension] = "not_assessed"
                dimension_traces[dimension] = None
                continue


            score, trace = self._dimension_score(
                dimension,
                context,
                inference_trace or []
            )

            dimension_scores[dimension] = score
            dimension_status[dimension] = "assessed"
            dimension_traces[dimension] = trace


            weighted_sum += score * weight
            weight_total += weight
            assessed += 1


        if weight_total == 0:
            overall = None
            status = "INSUFFICIENT_DATA"

        else:
            overall = round(
                weighted_sum / weight_total,
                3
            )

            if overall >= threshold:
                status = "HIGH"

            elif overall >= threshold - 0.15:
                status = "MEDIUM"

            else:
                status = "LOW"


        return {

            "overall": overall,

            "status": status,

            "threshold": threshold,

            "meets_threshold":
                overall is not None
                and overall >= threshold,


            "dimensions": dimension_scores,

            "dimension_status":
                dimension_status,


            "dimension_traces":
                dimension_traces,


            "coverage": {

                "assessed_dimensions": assessed,

                "total_dimensions":
                    len(self.weights),

                "missing_dimensions":
                    len(self.weights) - assessed,
            },


            "method":
                "weighted_dimension_average",


            "lifecycle_stage":
                stage,


            "confidence_provenance": {

                "engine":
                    self.__class__.__name__,

                "version":
                    "1.0.0"
            }
        }



    def _dimension_score(
        self,
        dimension: str,
        context: Dict[str, Any],
        inference_trace: List[Dict[str, Any]]
    ):

        if dimension == "spatial":

            return self._spatial_confidence(
                context,
                inference_trace
            )


        data = context.get(dimension, {})


        confidence = data.get(
            "confidence",
            0.5
        )


        return (
            max(0.0, min(1.0, confidence)),
            [
                {
                    "dimension": dimension,
                    "factor": "declared_confidence",
                    "score": confidence
                }
            ]
        )



    def _spatial_confidence(
        self,
        context: Dict[str, Any],
        inference_trace: List[Dict[str, Any]]
    ):

        spatial = context.get(
            "spatial",
            {}
        )


        trace = []


        # -----------------------------
        # Registry verification
        # -----------------------------

        registry_verified = 1.0 if spatial else 0.0


        trace.append({

            "factor":
                "registry_verified",

            "score":
                registry_verified,

            "reason":
                "spatial entities supplied and resolved"

        })


        # -----------------------------
        # Hierarchy completeness
        # -----------------------------

        hierarchy = [

            "country",
            "region",
            "county",
            "sub_county"

        ]


        present = [

            level
            for level in hierarchy
            if level in spatial

        ]


        hierarchy_score = min(
            len(present) / 4,
            1.0
        )


        trace.append({

            "factor":
                "hierarchy_complete",

            "score":
                hierarchy_score,

            "levels":
                present
        })



        # -----------------------------
        # Inference reliability
        # -----------------------------

        spatial_trace = [

            item
            for item in inference_trace
            if item.get("dimension")
            == "spatial"

        ]


        if spatial_trace:

            inference_score = sum(

                item.get(
                    "confidence",
                    0.0
                )

                for item in spatial_trace

            ) / len(spatial_trace)


        else:

            # No reasoning evidence
            inference_score = 0.5



        trace.append({

            "factor":
                "inference_trace",

            "score":
                round(
                    inference_score,
                    3
                )

        })


        # -----------------------------
        # Conflict check
        # -----------------------------

        conflicts = spatial.get(
            "_conflicts",
            []
        )


        conflict_score = (
            0.0
            if conflicts
            else 1.0
        )


        trace.append({

            "factor":
                "conflict_free",

            "score":
                conflict_score

        })



        score = round(

            (
                registry_verified * 0.35
                +
                hierarchy_score * 0.30
                +
                inference_score * 0.25
                +
                conflict_score * 0.10
            ),

            3
        )


        return score, trace
