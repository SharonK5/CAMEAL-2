"""
Merge Policy – defines how to merge context dictionaries.
"""

from typing import Dict, Any
from enum import Enum


class MergeConflictResolution(Enum):
    NEW_WINS = "new_wins"
    EXISTING_WINS = "existing_wins"
    MERGE = "merge"


class MergePolicy:
    def __init__(self, conflict_resolution: MergeConflictResolution = MergeConflictResolution.MERGE):
        self.conflict_resolution = conflict_resolution

    def merge(self, existing: Dict[str, Any], new: Dict[str, Any]) -> Dict[str, Any]:
        """
        Merge two context dictionaries according to the policy.
        """
        if self.conflict_resolution == MergeConflictResolution.NEW_WINS:
            return {**existing, **new}
        elif self.conflict_resolution == MergeConflictResolution.EXISTING_WINS:
            return {**new, **existing}
        else:  # MERGE – recursive deep merge
            return self._deep_merge(existing, new)

    def _deep_merge(self, base: Dict[str, Any], override: Dict[str, Any]) -> Dict[str, Any]:
        result = base.copy()
        for key, value in override.items():
            if key in result and isinstance(result[key], dict) and isinstance(value, dict):
                result[key] = self._deep_merge(result[key], value)
            else:
                result[key] = value
        return result
