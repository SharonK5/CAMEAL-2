# repository/factory.py
"""
Factory for creating repository instances with correct dependencies.
"""

from typing import Optional

from .base import Repository
from .sector import SectorConfig
from .registry import RepositoryRegistry

# Import providers (abstract dependencies)
from .providers import StorageProvider, VectorProvider, GraphProvider, ModelProvider

# Import event bus (from kernel)
from kernel.events import EventBus


class RepositoryFactory:
    """
    Factory for instantiating repositories with dependency injection.

    Usage:
        factory = RepositoryFactory(storage, event_bus)
        raw_repo = factory.create_raw_repository()
        RepositoryRegistry.register("raw", raw_repo)
    """

    def __init__(
        self,
        storage_provider: StorageProvider,
        event_bus: EventBus,
        vector_provider: Optional[VectorProvider] = None,
        graph_provider: Optional[GraphProvider] = None,
        model_provider: Optional[ModelProvider] = None,
    ):
        self._storage = storage_provider
        self._event_bus = event_bus
        self._vector = vector_provider
        self._graph = graph_provider
        self._model = model_provider

    # ---------- Data Memory ----------
    def create_raw_repository(
        self,
        base_path: str = "raw/",
        sector: Optional[SectorConfig] = None,
    ) -> Repository:
        from .raw_repository import RawRepository
        return RawRepository(
            storage_provider=self._storage,
            event_bus=self._event_bus,
            base_path=base_path,
            sector=sector,
        )

    def create_evidence_repository(
        self,
        sector: Optional[SectorConfig] = None,
    ) -> Repository:
        from .evidence_repository import EvidenceRepository
        return EvidenceRepository(
            event_bus=self._event_bus,
            sector=sector,
        )

    def create_knowledge_repository(
        self,
        sector: Optional[SectorConfig] = None,
    ) -> Repository:
        from .knowledge_repository import KnowledgeRepository
        return KnowledgeRepository(
            event_bus=self._event_bus,
            sector=sector,
        )

    # ... continue for all other repositories (similar pattern)
    # For brevity, I've shown a few; the rest follow the same pattern.

    def create_decision_repository(
        self,
        sector: Optional[SectorConfig] = None,
    ) -> Repository:
        from .decision_repository import DecisionRepository
        return DecisionRepository(
            event_bus=self._event_bus,
            sector=sector,
        )

    # etc.
