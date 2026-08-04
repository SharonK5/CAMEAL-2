from .base import BaseNormalizer


class OperationalNormalizer(BaseNormalizer):
    """Normalizer for operational / business process values."""

    dimension = "operational"

    def normalize(self, value):
        if value is None:
            return None

        if not isinstance(value, str):
            value = str(value)

        normalized = value.strip()
        # (Future: transform to internal operation codes)

        return self.result(original=value, normalized=normalized)
