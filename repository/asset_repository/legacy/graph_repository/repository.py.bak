# repository/intelligence_memory/graph_repository/repository.py
import uuid
import logging
from typing import Dict, Any, List, Optional

from ...foundation.base import Repository
from ...foundation.exceptions import EntityNotFoundError, DuplicateEntityError
from ...foundation.events import RepositoryEvent

from .models import GraphNode, GraphEdge, Ontology, CausalModel
from .validators import GraphValidator

from kernel.events import EventBus
from kernel.lifecycle import HealthStatus

logger = logging.getLogger(__name__)


class GraphRepository(Repository):
    """Repository for knowledge graphs, ontologies, and causal models."""

    def __init__(self, event_bus: Optional[EventBus] = None, sector=None):
        super().__init__(event_bus=event_bus, sector=sector)
        self._nodes: Dict[str, GraphNode] = {}
        self._edges: Dict[str, GraphEdge] = {}
        self._ontologies: Dict[str, Ontology] = {}
        self._causal_models: Dict[str, CausalModel] = {}
        self._validator = GraphValidator()

    def start(self) -> None:
        self._initialized = True
        self._running = True
        logger.info("GraphRepository started")

    def stop(self) -> None:
        self._initialized = False
        self._running = False
        logger.info("GraphRepository stopped")

    def health(self) -> HealthStatus:
        return HealthStatus.HEALTHY if self._initialized else HealthStatus.UNHEALTHY

    # ---------- Nodes ----------
    def store_node(self, node: GraphNode) -> str:
        self._validator.validate_node(node)
        if not node.id:
            node.id = str(uuid.uuid4())
        if node.id in self._nodes:
            raise DuplicateEntityError(f"Node '{node.id}' already exists")
        self._nodes[node.id] = node
        return node.id

    def get_node(self, node_id: str) -> Optional[GraphNode]:
        return self._nodes.get(node_id)

    def search_nodes(self, label: Optional[str] = None, node_type: Optional[str] = None) -> List[GraphNode]:
        results = []
        for node in self._nodes.values():
            if label and node.label != label:
                continue
            if node_type and node.type != node_type:
                continue
            results.append(node)
        return results

    def delete_node(self, node_id: str) -> bool:
        if node_id in self._nodes:
            del self._nodes[node_id]
            # Optionally delete edges referencing this node
            return True
        return False

    # ---------- Edges ----------
    def store_edge(self, edge: GraphEdge) -> str:
        self._validator.validate_edge(edge)
        # Validate that source and target nodes exist
        if edge.source_id not in self._nodes:
            raise EntityNotFoundError(f"Source node '{edge.source_id}' not found")
        if edge.target_id not in self._nodes:
            raise EntityNotFoundError(f"Target node '{edge.target_id}' not found")
        if not edge.id:
            edge.id = str(uuid.uuid4())
        if edge.id in self._edges:
            raise DuplicateEntityError(f"Edge '{edge.id}' already exists")
        self._edges[edge.id] = edge
        return edge.id

    def get_edge(self, edge_id: str) -> Optional[GraphEdge]:
        return self._edges.get(edge_id)

    def get_edges_for_node(self, node_id: str) -> List[GraphEdge]:
        return [e for e in self._edges.values() if e.source_id == node_id or e.target_id == node_id]

    def delete_edge(self, edge_id: str) -> bool:
        if edge_id in self._edges:
            del self._edges[edge_id]
            return True
        return False

    # ---------- Ontologies ----------
    def store_ontology(self, ontology: Ontology) -> str:
        self._validator.validate_ontology(ontology)
        if not ontology.id:
            ontology.id = str(uuid.uuid4())
        if ontology.id in self._ontologies:
            raise DuplicateEntityError(f"Ontology '{ontology.id}' already exists")
        self._ontologies[ontology.id] = ontology
        return ontology.id

    def get_ontology(self, ontology_id: str) -> Optional[Ontology]:
        return self._ontologies.get(ontology_id)

    def get_ontology_by_name(self, name: str) -> Optional[Ontology]:
        for onto in self._ontologies.values():
            if onto.name == name:
                return onto
        return None

    # ---------- Causal Models ----------
    def store_causal_model(self, model: CausalModel) -> str:
        self._validator.validate_causal_model(model)
        if not model.id:
            model.id = str(uuid.uuid4())
        if model.id in self._causal_models:
            raise DuplicateEntityError(f"Causal model '{model.id}' already exists")
        self._causal_models[model.id] = model
        return model.id

    def get_causal_model(self, model_id: str) -> Optional[CausalModel]:
        return self._causal_models.get(model_id)

    # ---------- Base Repository ----------
    def get(self, entity_id: str) -> Optional[Dict[str, Any]]:
        if entity_id in self._nodes:
            return self._nodes[entity_id].to_dict()
        if entity_id in self._edges:
            return self._edges[entity_id].to_dict()
        if entity_id in self._ontologies:
            return self._ontologies[entity_id].to_dict()
        if entity_id in self._causal_models:
            return self._causal_models[entity_id].to_dict()
        return None

    def store(self, obj: Dict[str, Any]) -> str:
        obj_type = obj.get("type")
        if obj_type == "node":
            return self.store_node(GraphNode(**obj))
        elif obj_type == "edge":
            return self.store_edge(GraphEdge(**obj))
        elif obj_type == "ontology":
            return self.store_ontology(Ontology(**obj))
        elif obj_type == "causal_model":
            return self.store_causal_model(CausalModel(**obj))
        else:
            raise ValueError(f"Unknown graph type: {obj_type}")

    def update(self, entity_id: str, changes: Dict[str, Any]) -> str:
        if entity_id in self._nodes:
            node = self._nodes[entity_id]
            for key, value in changes.items():
                if hasattr(node, key):
                    setattr(node, key, value)
            node.touch()
            return entity_id
        elif entity_id in self._edges:
            edge = self._edges[entity_id]
            for key, value in changes.items():
                if hasattr(edge, key):
                    setattr(edge, key, value)
            edge.touch()
            return entity_id
        else:
            raise EntityNotFoundError(f"Entity '{entity_id}' not found")

    def search(self, query: Dict[str, Any]) -> List[Dict[str, Any]]:
        label = query.get("label")
        node_type = query.get("type")
        results = self.search_nodes(label, node_type)
        return [n.to_dict() for n in results]

    def delete(self, entity_id: str) -> bool:
        if entity_id in self._nodes:
            return self.delete_node(entity_id)
        if entity_id in self._edges:
            return self.delete_edge(entity_id)
        if entity_id in self._ontologies:
            del self._ontologies[entity_id]
            return True
        if entity_id in self._causal_models:
            del self._causal_models[entity_id]
            return True
        return False
