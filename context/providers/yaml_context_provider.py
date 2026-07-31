from pathlib import Path
import yaml
import warnings
from context.governance import GovernanceContext
from .context_provider import ContextProvider
from context.registry.institutional import InstitutionalContext
from context.registry.jurisdictional import JurisdictionalContext
from context.registry.spatial import SpatialContext
from context.registry.temporal import TemporalContext
from context.registry.operational import OperationalContext
from context.normalizers.registry import get_normalizer   # <-- new import


class YamlContextProvider(ContextProvider):
    def __init__(self, directory: Path):
        self._directory = directory
        self._contexts = {}
        self._loaded = False

    @staticmethod
    def _normalize_value(value, normalizer):
        """
        Recursively normalize all strings in a value using the given normalizer.
        Leaves non‑string values unchanged (except dicts/lists).
        """
        if value is None:
            return None
        if isinstance(value, str):
            result = normalizer.normalize(value)
            # normalizer returns None for None input, but we already checked
            return result["normalized"] if result is not None else value
        elif isinstance(value, dict):
            return {
                k: YamlContextProvider._normalize_value(v, normalizer)
                for k, v in value.items()
            }
        elif isinstance(value, list):
            return [
                YamlContextProvider._normalize_value(v, normalizer)
                for v in value
            ]
        else:
            # ints, floats, bools, etc. – leave as‑is
            return value

    def _load(self):
        if self._loaded:
            return
        if not self._directory.exists():
            raise FileNotFoundError(f"Context directory not found: {self._directory}")

        for yaml_file in sorted(self._directory.glob("*.yaml")):
            with open(yaml_file, "r", encoding="utf-8") as f:
                data = yaml.safe_load(f)
                if not data:
                    warnings.warn(f"Empty YAML file: {yaml_file}", UserWarning)
                    continue

                # --- Normalize each dimension’s data ---
                # For each dimension, get the raw dict and (if a normalizer exists)
                # recursively normalize all strings inside it.
                dimension_map = {
                    "institutional": InstitutionalContext,
                    "jurisdictional": JurisdictionalContext,
                    "spatial": SpatialContext,
                    "temporal": TemporalContext,
                    "operational": OperationalContext,
                }

                normalized_data = {}
                for dim, context_class in dimension_map.items():
                    raw = data.get(dim, {})
                    normalizer = get_normalizer(dim)
                    if normalizer is not None:
                        raw = self._normalize_value(raw, normalizer)
                    normalized_data[dim] = raw

                # Build the context objects using the normalized dicts
                inst = InstitutionalContext.from_dict(normalized_data["institutional"])
                jur = JurisdictionalContext.from_dict(normalized_data["jurisdictional"])
                spa = SpatialContext.from_dict(normalized_data["spatial"])
                tmp = TemporalContext.from_dict(normalized_data["temporal"])
                op = OperationalContext.from_dict(normalized_data["operational"])

                ctx = GovernanceContext(
                    institutional=inst,
                    jurisdictional=jur,
                    spatial=spa,
                    temporal=tmp,
                    operational=op,
                    metadata=tuple(data.get("metadata", {}).items())
                )

                identifier = inst.identifier
                if identifier in self._contexts:
                    warnings.warn(
                        f"Duplicate identifier '{identifier}' in {yaml_file}",
                        UserWarning
                    )
                self._contexts[identifier] = ctx

        self._loaded = True

    def get(self, identifier: str) -> GovernanceContext | None:
        self._load()
        return self._contexts.get(identifier)

    def list_identifiers(self):
        self._load()
        return tuple(self._contexts.keys())

    def load_all(self):
        self._load()
        return tuple(self._contexts.values())
