# repository/data_memory/knowledge_repository/ontology.py
from typing import Dict, List, Optional


class OntologyManager:
    """
    Manages relationships between concepts, entities, and other knowledge objects.
    """

    def __init__(self):
        self._relations: Dict[str, List[Dict[str, str]]] = {}

    def add_relation(self, source_id: str, target_id: str, relation_type: str) -> None:
        """Add a relationship between two knowledge objects."""
        if source_id not in self._relations:
            self._relations[source_id] = []
        self._relations[source_id].append({
            "target": target_id,
            "type": relation_type,
        })

    def get_relations(self, source_id: str) -> List[Dict[str, str]]:
        """Get all outgoing relations for a knowledge object."""
        return self._relations.get(source_id, [])

    def get_related(self, source_id: str, relation_type: Optional[str] = None) -> List[str]:
        """Get all related object IDs, optionally filtered by relation type."""
        relations = self.get_relations(source_id)
        if relation_type:
            return [r["target"] for r in relations if r["type"] == relation_type]
        return [r["target"] for r in relations]

    def clear(self) -> None:
        self._relations.clear()
