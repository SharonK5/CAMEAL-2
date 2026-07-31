"""
Context Merger – merges contexts with policy.
"""

from typing import Dict, Any
from .policies.merge_policy import MergePolicy, MergeConflictResolution


class ContextMerger:
    def __init__(self, policy: MergePolicy = None):
        self.policy = policy or MergePolicy(MergeConflictResolution.MERGE)

    def merge(self, existing: Dict[str, Any], new: Dict[str, Any]) -> Dict[str, Any]:
        """
        Merge two context dictionaries.
        """
        return self.policy.merge(existing, new)
