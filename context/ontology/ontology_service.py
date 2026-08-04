"""
Ontology Service – provides hierarchical reasoning using the registry.
"""

from typing import List, Optional, Any
from context.registry.registry_service import RegistryService


class ContextOntologyService:

    def __init__(self, registry: RegistryService):
        self.registry = registry


    def exists(self, entity: str) -> bool:
        """
        Check whether an entity exists in the ontology.
        """
        return self.registry.has_entity(entity)


    def get_entity(self, entity: str) -> Optional[dict]:
        """
        Return entity metadata from registry.
        """
        return self.registry.get_entity(entity)


    def contains(
        self,
        parent: str,
        child: str
    ) -> bool:

        if parent == child:
            return True

        ancestors = self.get_ancestors(child)

        return parent in ancestors


    def get_parent(
        self,
        entity: str
    ) -> Optional[str]:

        return self.registry.get_parent(entity)


    def get_ancestors(
        self,
        entity: str
    ) -> List[str]:

        return self.registry.get_ancestors(entity)


    def get_children(
        self,
        entity: str
    ) -> List[str]:

        return self.registry.get_children(entity)
