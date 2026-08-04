from .base import BaseNormalizer


class SpatialNormalizer(BaseNormalizer):
    dimension = "spatial"

    # Temporary alias map – later replace with registry/ontology
    ALIASES = {
        "nairobi": "Nairobi",
        "nbi": "Nairobi",
        "kisumu": "Kisumu",
        "kis": "Kisumu",
        "kakamega": "Kakamega",
        "kak": "Kakamega",
    }

    def normalize(self, value):
        if value is None:
            return None
        if not isinstance(value, str):
            value = str(value)

        stripped = value.strip()
        # Case‑insensitive lookup
        canonical = self.ALIASES.get(stripped.lower(), stripped)
        return self.result(original=value, normalized=canonical)
