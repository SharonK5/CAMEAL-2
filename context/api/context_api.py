"""
Public Context API.

External entry point for context operations.
"""

from typing import Optional

from .models.context import GovernanceContext
from .construction.construction_engine import ConstructionEngine
from .registries.context_registry import ContextRegistry



class ContextAPI:

    """
    Public facade for context management.

    Hides:
    - construction pipeline
    - registry implementation
    - validation internals
    """

    def __init__(
        self,
        construction_engine: ConstructionEngine,
        registry: ContextRegistry,
    ):

        self.engine = construction_engine
        self.registry = registry



    def create_context(
        self,
        evidence,
        metadata=None,
    ) -> GovernanceContext:

        context = self.engine.build(
            evidence=evidence,
            metadata=metadata,
        )

        self.registry.register(
            context
        )

        return context



    def get_context(
        self,
        context_id: str,
    ) -> Optional[GovernanceContext]:

        return self.registry.get(
            context_id
        )



    def validate_context(
        self,
        context: GovernanceContext,
    ) -> bool:

        return self.engine.validate(
            context
        )



    def list_contexts(self):

        return self.registry.list_all()
