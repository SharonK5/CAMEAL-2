"""
Chunking Decision Engine

Determines chunking strategy using externalized policies.

Architectural rules:
- No registry creation
- No runtime singleton access
- No hardcoded chunking policy
- Policy decisions come from PolicyRegistry
"""

from __future__ import annotations

from typing import Any, Dict


class ChunkingDecisionEngine:
    """
    Resolves chunking decisions from governance policies.

    The engine does not own policy storage.
    PolicyRegistry is injected by the runtime layer.
    """

    def __init__(
        self,
        policy_registry,
    ) -> None:

        self.policy_registry = policy_registry


    def decide(
        self,
        policy_name: str = "chunking",
    ) -> Dict[str, Any]:
        """
        Resolve chunking configuration.

        Example:
        {
            chunk_size: 500,
            overlap: 100,
            strategy: semantic
        }
        """

        policy = self.policy_registry.resolve_policy(
            policy_name
        )

        return policy.data
