"""
CAMEAL Source Confidence Calculator

Evaluates confidence in the origin and lineage of evidence.

Dimensions:
- Source reliability
- Source authority
- Provenance completeness
- Source authenticity

Does not evaluate:
- Evidence meaning
- Context completeness
- Model interpretation
"""

from typing import Dict, Any


class SourceConfidenceResult:
    """
    Structured result for source confidence evaluation.
    """

    def __init__(
        self,
        score: float,
        factors: Dict[str, float],
        explanation: list[str],
    ):
        self.score = score
        self.factors = factors
        self.explanation = explanation

    def to_dict(self):
        return {
            "score": self.score,
            "factors": self.factors,
            "explanation": self.explanation,
        }


class SourceConfidenceCalculator:
    """
    Calculates evidence source confidence.

    Score range:
        0.0 - 1.0

    Example:
        1.0 = highly trusted source
        0.5 = uncertain source
        0.0 = untrusted source
    """

    DEFAULT_WEIGHTS = {
        "source_reliability": 0.30,
        "source_authority": 0.25,
        "provenance_completeness": 0.25,
        "source_authenticity": 0.20,
    }


    def __init__(
        self,
        weights: Dict[str, float] | None = None
    ):
        self.weights = (
            weights
            if weights
            else self.DEFAULT_WEIGHTS
        )


    def evaluate(
        self,
        evidence: Dict[str, Any]
    ) -> SourceConfidenceResult:

        provenance = evidence.get(
            "provenance",
            {}
        )

        factors = {
            "source_reliability":
                self._source_reliability(
                    provenance
                ),

            "source_authority":
                self._source_authority(
                    provenance
                ),

            "provenance_completeness":
                self._provenance_completeness(
                    provenance
                ),

            "source_authenticity":
                self._source_authenticity(
                    provenance
                ),
        }


        score = sum(
            factors[key] * self.weights[key]
            for key in factors
        )


        explanation = self._explain(
            factors
        )


        return SourceConfidenceResult(
            score=round(score, 3),
            factors=factors,
            explanation=explanation
        )


    def _source_reliability(
        self,
        provenance: Dict[str, Any]
    ) -> float:

        source_type = provenance.get(
            "source_type"
        )

        reliability_map = {

            "government": 0.95,
            "international_organization": 0.95,
            "peer_reviewed": 0.95,
            "database": 0.85,
            "sensor": 0.85,
            "api": 0.80,
            "document": 0.70,
            "human": 0.60,
            "model": 0.50,
            "unknown": 0.20,
        }

        return reliability_map.get(
            source_type,
            0.20
        )


    def _source_authority(
        self,
        provenance: Dict[str, Any]
    ) -> float:

        authority = provenance.get(
            "authority_score"
        )

        if authority is not None:
            return min(
                max(authority, 0.0),
                1.0
            )

        return 0.5


    def _provenance_completeness(
        self,
        provenance: Dict[str, Any]
    ) -> float:

        required = [
            "source_id",
            "source_type",
            "origin",
            "collected_at",
            "created_by",
        ]

        present = sum(
            1
            for field in required
            if provenance.get(field)
        )

        return round(
            present / len(required),
            2
        )


    def _source_authenticity(
        self,
        provenance: Dict[str, Any]
    ) -> float:

        score = 0.0

        if provenance.get(
            "document_hash"
        ):
            score += 0.4

        if provenance.get(
            "source_url"
        ):
            score += 0.2

        if provenance.get(
            "signature_verified"
        ):
            score += 0.4

        return min(
            score,
            1.0
        )


    def _explain(
        self,
        factors: Dict[str, float]
    ) -> list[str]:

        explanations = []

        for name, value in factors.items():

            if value >= 0.85:
                explanations.append(
                    f"{name} is strong"
                )

            elif value < 0.50:
                explanations.append(
                    f"{name} requires review"
                )

        return explanations
