# repository/providers/graph.py
from abc import ABC, abstractmethod
from typing import Dict, Any, List, Optional


class GraphProvider(ABC):
    """Abstract base for graph database backends."""

    @abstractmethod
    def add_node(self, node_id: str, properties: Dict[str, Any]) -> None:
        pass

    @abstractmethod
    def add_edge(self, source: str, target: str, relationship: str, properties: Optional[Dict] = None) -> None:
        pass

    @abstractmethod
    def get_node(self, node_id: str) -> Optional[Dict[str, Any]]:
        pass

    @abstractmethod
    def query(self, query: str, params: Optional[Dict] = None) -> List[Dict[str, Any]]:
        pass
