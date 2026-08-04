"""
CAMEAL Temporal Confidence Evaluator

Evaluates the temporal reliability of evidence.

Temporal Confidence dimensions:

- Data freshness
- Timeliness
- Validity period
- Version currency
- Temporal completeness

Does NOT:
- Modify evidence timestamps
- Determine evidence truth
- Replace domain-specific temporal rules
"""

from datetime import datetime, timezone
from typing import Dict, Any


class TemporalConfidence:
    """
    Calculates temporal confidence for evidence objects.
    """

    DEFAULT_WEIGHTS = {
        "freshness": 0.35,
        "timeliness": 0.25,
        "validity_period": 0.20,
        "version_currency": 0.10,
        "temporal_completeness": 0.10,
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
        evidence: Dict[str, Any],
        reference_time: datetime | None = None,
    ) -> Dict[str, Any]:

        reference_time = (
            reference_time
            or datetime.now(timezone.utc)
        )

        scores = {}

        scores["freshness"] = (
            self._freshness_score(
                evidence,
                reference_time
            )
        )

        scores["timeliness"] = (
            self._timeliness_score(
                evidence
            )
        )

        scores["validity_period"] = (
            self._validity_score(
                evidence,
                reference_time
            )
        )

        scores["version_currency"] = (
            self._version_score(
                evidence
            )
        )

        scores["temporal_completeness"] = (
            self._completeness_score(
                evidence
            )
        )


        overall = self._aggregate(scores)


        return {
            "dimension": "temporal_confidence",
            "score": round(overall, 3),
            "components": {
                key: round(value, 3)
                for key, value in scores.items()
            },
            "explanation":
                self._explain(scores)
        }


    def _freshness_score(
        self,
        evidence,
        reference_time
    ) -> float:

        collected_at = (
            evidence
            .get("provenance", {})
            .get("collected_at")
        )

        if not collected_at:
            return 0.0


        timestamp = self._parse_date(
            collected_at
        )

        if not timestamp:
            return 0.0


        age_days = (
            reference_time - timestamp
        ).days


        if age_days <= 30:
            return 1.0

        if age_days <= 180:
            return 0.85

        if age_days <= 365:
            return 0.65

        if age_days <= 730:
            return 0.40

        return 0.20



    def _timeliness_score(
        self,
        evidence
    ) -> float:

        metadata = evidence.get(
            "temporal",
            {}
        )

        if metadata.get(
            "timeliness"
        ) == "real_time":
            return 1.0

        if metadata.get(
            "timeliness"
        ) == "periodic":
            return 0.8

        if metadata.get(
            "timeliness"
        ) == "historical":
            return 0.5

        return 0.3



    def _validity_score(
        self,
        evidence,
        reference_time
    ) -> float:

        temporal = evidence.get(
            "temporal",
            {}
        )

        expires = temporal.get(
            "valid_until"
        )

        if not expires:
            return 0.7


        expiry = self._parse_date(
            expires
        )

        if not expiry:
            return 0.0


        if expiry >= reference_time:
            return 1.0

        return 0.2



    def _version_score(
        self,
        evidence
    ) -> float:

        version = evidence.get(
            "version"
        )

        if version:
            return 1.0

        return 0.5



    def _completeness_score(
        self,
        evidence
    ) -> float:

        temporal = evidence.get(
            "temporal",
            {}
        )

        required = [
            "created_at",
            "collected_at",
            "period",
        ]

        present = sum(
            1
            for field in required
            if field in temporal
        )

        return present / len(required)



    def _aggregate(
        self,
        scores
    ) -> float:

        return sum(
            scores[key] * self.weights[key]
            for key in scores
        )



    def _parse_date(
        self,
        value
    ):

        try:
            return datetime.fromisoformat(
                value.replace(
                    "Z",
                    "+00:00"
                )
            )

        except (
            ValueError,
            AttributeError
        ):
            return None



    def _explain(
        self,
        scores
    ):

        weakest = min(
            scores,
            key=scores.get
        )

        strongest = max(
            scores,
            key=scores.get
        )

        return {
            "strongest_factor": strongest,
            "weakest_factor": weakest
        }
