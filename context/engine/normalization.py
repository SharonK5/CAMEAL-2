"""
CAMEAL Context Normalization Engine

Responsible for converting heterogeneous context inputs
into canonical CAMEAL context representations.
"""

from ..normalizers.spatial import SpatialNormalizer
from ..normalizers.temporal import TemporalNormalizer
from ..normalizers.jurisdictional import JurisdictionalNormalizer
from ..normalizers.institutional import InstitutionalNormalizer
from ..normalizers.operational import OperationalNormalizer


class ContextNormalizer:

    def __init__(self):

        self.normalizers = {
            "spatial": SpatialNormalizer(),
            "temporal": TemporalNormalizer(),
            "jurisdictional": JurisdictionalNormalizer(),
            "institutional": InstitutionalNormalizer(),
            "operational": OperationalNormalizer(),
        }


    def normalize(self, context):

        normalized = {}

        for dimension, value in context.items():

            normalizer = self.normalizers.get(dimension)

            if normalizer:
                normalized[dimension] = normalizer.normalize(value)

            else:
                normalized[dimension] = value

        return normalized
