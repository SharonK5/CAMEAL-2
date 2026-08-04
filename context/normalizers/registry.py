"""
Registry for all normalizers – keeps instantiation centralised.
"""

from .base import BaseNormalizer   # <-- add this import
from .spatial import SpatialNormalizer
from .temporal import TemporalNormalizer
from .institutional import InstitutionalNormalizer
from .jurisdictional import JurisdictionalNormalizer
from .operational import OperationalNormalizer

# If you added NullNormalizer, keep it here
class NullNormalizer(BaseNormalizer):
    dimension = "unknown"

    def normalize(self, value):
        return self.result(original=value, normalized=value)


# Pre‑instantiated normalizers
NORMALIZERS = {
    "spatial": SpatialNormalizer(),
    "temporal": TemporalNormalizer(),
    "institutional": InstitutionalNormalizer(),
    "jurisdictional": JurisdictionalNormalizer(),
    "operational": OperationalNormalizer(),
}


def get_normalizer(dimension):
    return NORMALIZERS.get(dimension)
