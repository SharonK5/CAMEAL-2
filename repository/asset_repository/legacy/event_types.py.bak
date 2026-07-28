# repository/events/event_types.py
from dataclasses import dataclass
from .repository_events import RepositoryEvent

@dataclass
class RawDocumentCreated(RepositoryEvent):
    repository_name: str = "raw"
    event_type: str = "created"

@dataclass
class EvidenceValidated(RepositoryEvent):
    repository_name: str = "evidence"
    event_type: str = "validated"

@dataclass
class KnowledgeUpdated(RepositoryEvent):
    repository_name: str = "knowledge"
    event_type: str = "updated"

@dataclass
class DecisionApproved(RepositoryEvent):
    repository_name: str = "decision"
    event_type: str = "approved"

@dataclass
class EvaluationCompleted(RepositoryEvent):
    repository_name: str = "evaluation"
    event_type: str = "completed"

@dataclass
class LearningUpdated(RepositoryEvent):
    repository_name: str = "learning"
    event_type: str = "updated"
