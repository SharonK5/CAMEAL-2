from .base import BaseNormalizer


class InstitutionalNormalizer(BaseNormalizer):
    """Normalizer for institutional / organisational values."""

    dimension = "institutional"

    def normalize(self, value):
        if value is None:
            return None

        if not isinstance(value, str):
            value = str(value)

        normalized = value.strip()
        # (Future: lookup in institutional registry, acronym expansion, etc.)

        return self.result(original=value, normalized=normalized)
