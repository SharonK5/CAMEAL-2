# repository/learning_memory/learning_repository/models.py
from dataclasses import dataclass, field
from typing import Optional, Dict, Any, List

from ...foundation.models import BaseEntity


@dataclass
class KnowledgeUpdate(BaseEntity):
    """An update to knowledge based on learning."""
    description: str
    domain: str
    source: str  # e.g., lesson_id, evaluation_id
    updated_entity: str  # e.g., "concept", "policy", "model"
    updated_entity_id: Optional[str] = None
    change_summary: Optional[str] = None


@dataclass
class ImprovementAction(BaseEntity):
    """An action taken to improve the system."""
    description: str
    domain: str
    priority: str  # high, medium, low
    status: str = "pending"  # pending, in_progress, completed
    assigned_to: Optional[str] = None
    due_date: Optional[str] = None


@dataclass
class AdaptationEvent(BaseEntity):
    """An adaptation event triggered by learning."""
    description: str
    domain: str
    trigger: str  # e.g., "evaluation_result", "feedback", "outcome"
    action: str  # e.g., "model_update", "rule_change", "strategy_revision"
    parameters: Dict[str, Any] = field(default_factory=dict)
    outcome: Optional[str] = None


@dataclass
class FeedbackSignal(BaseEntity):
    """A feedback signal from users or systems."""
    entity_id: str
    entity_type: str  # e.g., "decision", "recommendation", "prediction"
    feedback: str
    rating: Optional[float] = None  # 0.0 – 1.0
    source: Optional[str] = None
    action_taken: Optional[str] = None


@dataclass
class Lesson(BaseEntity):
    """A lesson learned, capturing knowledge for adaptation."""
    title: str
    description: str
    domain: str
    source: str  # e.g., evaluation_id, feedback_id
    applicability: List[str] = field(default_factory=list)  # domains or contexts
    recommendations: List[str] = field(default_factory=list)
    adaptations: List[AdaptationEvent] = field(default_factory=list)
