# repository/api.py
"""
CAMEAL Repository Layer – Public API (full).

All public components are exported here to avoid circular import issues.
Use: from repository import RawRepository, EvidenceRepository, ...
"""

# Core
from .base import Repository
from .models import BaseEntity, EntityStatus
from .exceptions import (
    RepositoryError,
    EntityNotFoundError,
    DuplicateEntityError,
    ValidationError,
    StorageError,
    SearchError,
)
from .registry import RepositoryRegistry
from .factory import RepositoryFactory
from .sector import SectorConfig
from .sector_registry import SectorRegistry

# Providers (abstract dependencies)
from .providers import StorageProvider, VectorProvider, GraphProvider, ModelProvider

# Events
from .events.repository_events import RepositoryEvent
from .events.event_types import (
    RawDocumentCreated,
    EvidenceValidated,
    KnowledgeUpdated,
    DecisionApproved,
    EvaluationCompleted,
    LearningUpdated,
)

# Monitoring
from .monitoring.health import check_repository_health
from .monitoring.metrics import RepositoryMetrics

# ---------- Data Memory ----------
from .raw_repository import RawRepository
from .evidence_repository import EvidenceRepository
from .knowledge_repository import KnowledgeRepository
from .research_repository import ResearchRepository
from .document_repository import DocumentRepository

# ---------- Intelligence Memory ----------
from .assessment_repository import AssessmentRepository
from .analytics_repository import AnalyticsRepository
from .vector_repository import VectorRepository
from .graph_repository import GraphRepository
from .model_repository import ModelRepository

# ---------- Decision Memory ----------
from .strategy_repository import StrategyRepository
from .implementation_repository import ImplementationRepository
from .decision_repository import DecisionRepository

# ---------- Learning Memory ----------
from .evaluation_repository import EvaluationRepository
from .learning_repository import LearningRepository
from .query_history_repository import QueryHistoryRepository

# ---------- Governance Memory ----------
from .metadata_repository import MetadataRepository
from .governance_repository import GovernanceRepository


__all__ = [
    # Core
    "Repository",
    "BaseEntity",
    "EntityStatus",
    "RepositoryError",
    "EntityNotFoundError",
    "DuplicateEntityError",
    "ValidationError",
    "StorageError",
    "SearchError",
    "RepositoryRegistry",
    "RepositoryFactory",
    "SectorConfig",
    "SectorRegistry",

    # Providers
    "StorageProvider",
    "VectorProvider",
    "GraphProvider",
    "ModelProvider",

    # Events
    "RepositoryEvent",
    "RawDocumentCreated",
    "EvidenceValidated",
    "KnowledgeUpdated",
    "DecisionApproved",
    "EvaluationCompleted",
    "LearningUpdated",

    # Monitoring
    "check_repository_health",
    "RepositoryMetrics",

    # Data Memory
    "RawRepository",
    "EvidenceRepository",
    "KnowledgeRepository",
    "ResearchRepository",
    "DocumentRepository",

    # Intelligence Memory
    "AssessmentRepository",
    "AnalyticsRepository",
    "VectorRepository",
    "GraphRepository",
    "ModelRepository",

    # Decision Memory
    "StrategyRepository",
    "ImplementationRepository",
    "DecisionRepository",

    # Learning Memory
    "EvaluationRepository",
    "LearningRepository",
    "QueryHistoryRepository",

    # Governance Memory
    "MetadataRepository",
    "GovernanceRepository",
]
