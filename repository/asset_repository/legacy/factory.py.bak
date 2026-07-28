# repository/foundation/factory.py
"""
Factory for creating repository instances with correct dependencies.

Provides dependency injection and simplifies repository instantiation.
"""

from typing import Optional

from .base import Repository
from .sector import SectorConfig
from .registry import RepositoryRegistry

# Abstract providers (will be implemented by kernel)
from ..providers import StorageProvider, VectorProvider, GraphProvider, ModelProvider

# Event bus from kernel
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
        from ..data_memory.raw_repository import RawRepository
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
        from ..data_memory.evidence_repository import EvidenceRepository
        return EvidenceRepository(
            event_bus=self._event_bus,
            sector=sector,
        )

    def create_knowledge_repository(
        self,
        sector: Optional[SectorConfig] = None,
    ) -> Repository:
        from ..data_memory.knowledge_repository import KnowledgeRepository
        return KnowledgeRepository(
            event_bus=self._event_bus,
            sector=sector,
        )

    def create_research_repository(
        self,
        sector: Optional[SectorConfig] = None,
    ) -> Repository:
        from ..data_memory.research_repository import ResearchRepository
        return ResearchRepository(
            event_bus=self._event_bus,
            sector=sector,
        )

    # ---------- Intelligence Memory ----------
    def create_assessment_repository(
        self,
        sector: Optional[SectorConfig] = None,
    ) -> Repository:
        from ..intelligence_memory.assessment_repository import AssessmentRepository
        return AssessmentRepository(
            event_bus=self._event_bus,
            sector=sector,
        )

    def create_analytics_repository(
        self,
        sector: Optional[SectorConfig] = None,
    ) -> Repository:
        from ..intelligence_memory.analytics_repository import AnalyticsRepository
        return AnalyticsRepository(
            event_bus=self._event_bus,
            sector=sector,
        )

    def create_vector_repository(
        self,
        sector: Optional[SectorConfig] = None,
    ) -> Repository:
        if self._vector is None:
            raise ValueError("VectorProvider is required for VectorRepository")
        from ..intelligence_memory.vector_repository import VectorRepository
        return VectorRepository(
            vector_provider=self._vector,
            event_bus=self._event_bus,
            sector=sector,
        )

    def create_graph_repository(
        self,
        sector: Optional[SectorConfig] = None,
    ) -> Repository:
        if self._graph is None:
            raise ValueError("GraphProvider is required for GraphRepository")
        from ..intelligence_memory.graph_repository import GraphRepository
        return GraphRepository(
            graph_provider=self._graph,
            event_bus=self._event_bus,
            sector=sector,
        )

    def create_model_repository(
        self,
        sector: Optional[SectorConfig] = None,
    ) -> Repository:
        if self._model is None:
            raise ValueError("ModelProvider is required for ModelRepository")
        from ..intelligence_memory.model_repository import ModelRepository
        return ModelRepository(
            model_provider=self._model,
            event_bus=self._event_bus,
            sector=sector,
        )

    # ---------- Decision Memory ----------
    def create_strategy_repository(
        self,
        sector: Optional[SectorConfig] = None,
    ) -> Repository:
        from ..decision_memory.strategy_repository import StrategyRepository
        return StrategyRepository(
            event_bus=self._event_bus,
            sector=sector,
        )

    def create_implementation_repository(
        self,
        sector: Optional[SectorConfig] = None,
    ) -> Repository:
        from ..decision_memory.implementation_repository import ImplementationRepository
        return ImplementationRepository(
            event_bus=self._event_bus,
            sector=sector,
        )

    def create_decision_repository(
        self,
        sector: Optional[SectorConfig] = None,
    ) -> Repository:
        from ..decision_memory.decision_repository import DecisionRepository
        return DecisionRepository(
            event_bus=self._event_bus,
            sector=sector,
        )

    # ---------- Learning Memory ----------
    def create_evaluation_repository(
        self,
        sector: Optional[SectorConfig] = None,
    ) -> Repository:
        from ..learning_memory.evaluation_repository import EvaluationRepository
        return EvaluationRepository(
            event_bus=self._event_bus,
            sector=sector,
        )

    def create_learning_repository(
        self,
        sector: Optional[SectorConfig] = None,
    ) -> Repository:
        from ..learning_memory.learning_repository import LearningRepository
        return LearningRepository(
            event_bus=self._event_bus,
            sector=sector,
        )

    def create_query_history_repository(
        self,
        sector: Optional[SectorConfig] = None,
    ) -> Repository:
        from ..learning_memory.query_history_repository import QueryHistoryRepository
        return QueryHistoryRepository(
            event_bus=self._event_bus,
            sector=sector,
        )

    # ---------- Governance Memory ----------
    def create_metadata_repository(
        self,
        sector: Optional[SectorConfig] = None,
    ) -> Repository:
        from ..governance_memory.metadata_repository import MetadataRepository
        return MetadataRepository(
            event_bus=self._event_bus,
            sector=sector,
        )

    def create_governance_repository(
        self,
        sector: Optional[SectorConfig] = None,
    ) -> Repository:
        from ..governance_memory.governance_repository import GovernanceRepository
        return GovernanceRepository(
            event_bus=self._event_bus,
            sector=sector,
        )
