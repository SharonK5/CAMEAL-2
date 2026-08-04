"""
CAMEAL Confidence Calibrator

Responsible for improving confidence estimation accuracy over time.

Calibration adjusts confidence interpretation based on observed outcomes.

Inputs:
- predicted confidence scores
- actual validation outcomes
- human review results
- audit feedback
- model performance metrics

Does NOT:
- generate confidence scores
- override governance decisions
- remove human oversight
"""

from dataclasses import dataclass
from typing import List, Dict, Any
from datetime import datetime, timezone


@dataclass
class CalibrationRecord:
    """
    Historical confidence calibration observation.
    """

    evidence_id: str
    predicted_score: float
    observed_score: float
    outcome: str
    dimension: str
    timestamp: str


class ConfidenceCalibrator:
    """
    Learns whether confidence scores are accurately calibrated.
    """

    def __init__(
        self,
        minimum_samples: int = 50,
        tolerance: float = 0.05,
    ):

        self.minimum_samples = minimum_samples
        self.tolerance = tolerance

        self.history: List[
            CalibrationRecord
        ] = []


    def add_observation(
        self,
        evidence_id: str,
        predicted_score: float,
        observed_score: float,
        dimension: str,
        outcome: str,
    ):
        """
        Add validated calibration feedback.
        """

        record = CalibrationRecord(
            evidence_id=evidence_id,
            predicted_score=predicted_score,
            observed_score=observed_score,
            dimension=dimension,
            outcome=outcome,
            timestamp=datetime.now(
                timezone.utc
            ).isoformat(),
        )

        self.history.append(record)


    def calculate_bias(
        self,
        dimension: str | None = None,
    ) -> float:
        """
        Calculate systematic confidence bias.

        Positive value:
        model is over-confident.

        Negative value:
        model is under-confident.
        """

        records = self._filter_records(
            dimension
        )

        if not records:
            return 0.0


        differences = [
            r.predicted_score -
            r.observed_score
            for r in records
        ]

        return round(
            sum(differences) /
            len(differences),
            4
        )


    def calibration_status(
        self,
        dimension: str | None = None,
    ) -> Dict[str, Any]:
        """
        Evaluate calibration quality.
        """

        records = self._filter_records(
            dimension
        )

        if len(records) < self.minimum_samples:

            return {
                "status": "insufficient_data",
                "samples": len(records),
            }


        bias = self.calculate_bias(
            dimension
        )


        if abs(bias) <= self.tolerance:

            status = "well_calibrated"

        elif bias > 0:

            status = "over_confident"

        else:

            status = "under_confident"


        return {
            "status": status,
            "samples": len(records),
            "bias": bias,
            "dimension": dimension,
        }


    def recommend_adjustment(
        self,
        dimension: str,
    ) -> Dict[str, Any]:
        """
        Recommend threshold adjustment.

        Does not automatically modify policy.
        """

        bias = self.calculate_bias(
            dimension
        )


        adjustment = 0.0


        if bias > self.tolerance:

            adjustment = -0.05


        elif bias < -self.tolerance:

            adjustment = 0.05


        return {
            "dimension": dimension,
            "recommended_adjustment": adjustment,
            "requires_approval": True,
        }


    def _filter_records(
        self,
        dimension: str | None,
    ) -> List[CalibrationRecord]:

        if dimension is None:

            return self.history


        return [
            r
            for r in self.history
            if r.dimension == dimension
        ]
