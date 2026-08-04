from .base import BaseNormalizer


class TemporalNormalizer(BaseNormalizer):
    """Normalizer for temporal (date/time) values."""

    dimension = "temporal"

    def normalize(self, value):
        if value is None:
            return None

        if not isinstance(value, str):
            value = str(value)

        normalized = value.strip()
        # (Future: parse ISO formats, timezone handling, etc.)

        return self.result(original=value, normalized=normalized)
