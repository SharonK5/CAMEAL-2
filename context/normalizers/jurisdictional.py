from .base import BaseNormalizer


class JurisdictionalNormalizer(BaseNormalizer):
    """Normalizer for jurisdictional / legal territory values."""

    dimension = "jurisdictional"

    def normalize(self, value):
        if value is None:
            return None

        if not isinstance(value, str):
            value = str(value)

        normalized = value.strip()
        # (Future: map to standard jurisdiction codes, e.g., ISO 3166)

        return self.result(original=value, normalized=normalized)
