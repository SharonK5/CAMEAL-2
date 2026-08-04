"""
Context Registry.

Stores and retrieves governed contexts.

Persistence can later be replaced with:
- PostgreSQL
- Graph database
- Document store
- Event store
"""

from typing import Dict, Optional

from ..models.context import GovernanceContext



class ContextRegistry:

    """
    Runtime context registry.

    Responsible only for:
    - registration
    - lookup
    - lifecycle tracking
    """

    def __init__(self):

        self._contexts: Dict[
            str,
            GovernanceContext
        ] = {}



    def register(
        self,
        context: GovernanceContext,
    ) -> str:
        """
        Register context.
        """

        self._contexts[
            context.context_id
        ] = context


        return context.context_id



    def get(
        self,
        context_id: str,
    ) -> Optional[GovernanceContext]:
        """
        Retrieve context.
        """

        return self._contexts.get(
            context_id
        )



    def exists(
        self,
        context_id: str,
    ) -> bool:

        return (
            context_id
            in self._contexts
        )



    def list_all(self):

        return list(
            self._contexts.values()
        )



    def remove(
        self,
        context_id: str,
    ):

        return self._contexts.pop(
            context_id,
            None
        )
