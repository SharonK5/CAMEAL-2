# repository/learning_memory/learning_repository/repository.py
import uuid
import logging
from typing import Dict, Any, List, Optional

from ...foundation.base import Repository
from ...foundation.exceptions import EntityNotFoundError, DuplicateEntityError
from ...foundation.events import RepositoryEvent

from .models import Lesson, FeedbackSignal, AdaptationEvent, ImprovementAction, KnowledgeUpdate
from .validators import LearningValidator

from kernel.events import EventBus
from kernel.lifecycle import HealthStatus

logger = logging.getLogger(__name__)


class LearningRepository(Repository):
    """Repository for learning: lessons, feedback, adaptation events, improvements, knowledge updates."""

    def __init__(self, event_bus: Optional[EventBus] = None, sector=None):
        super().__init__(event_bus=event_bus, sector=sector)
        self._lessons: Dict[str, Lesson] = {}
        self._feedback: Dict[str, FeedbackSignal] = {}
        self._adaptations: Dict[str, AdaptationEvent] = {}
        self._improvements: Dict[str, ImprovementAction] = {}
        self._knowledge_updates: Dict[str, KnowledgeUpdate] = {}
        self._validator = LearningValidator()

    def start(self) -> None:
        self._initialized = True
        self._running = True
        logger.info("LearningRepository started")

    def stop(self) -> None:
        self._initialized = False
        self._running = False
        logger.info("LearningRepository stopped")

    def health(self) -> HealthStatus:
        return HealthStatus.HEALTHY if self._initialized else HealthStatus.UNHEALTHY

    # ---------- Lessons ----------
    def store_lesson(self, lesson: Lesson) -> str:
        self._validator.validate_lesson(lesson)
        if not lesson.id:
            lesson.id = str(uuid.uuid4())
        if lesson.id in self._lessons:
            raise DuplicateEntityError(f"Lesson '{lesson.id}' already exists")
        self._lessons[lesson.id] = lesson
        self.publish_event(RepositoryEvent(
            repository_name="learning",
            entity_id=lesson.id,
            event_type="created",
            payload={"title": lesson.title, "domain": lesson.domain},
        ))
        return lesson.id

    def get_lesson(self, lesson_id: str) -> Optional[Lesson]:
        return self._lessons.get(lesson_id)

    # ---------- Feedback ----------
    def store_feedback(self, feedback: FeedbackSignal) -> str:
        self._validator.validate_feedback(feedback)
        if not feedback.id:
            feedback.id = str(uuid.uuid4())
        if feedback.id in self._feedback:
            raise DuplicateEntityError(f"Feedback '{feedback.id}' already exists")
        self._feedback[feedback.id] = feedback
        return feedback.id

    def get_feedback(self, feedback_id: str) -> Optional[FeedbackSignal]:
        return self._feedback.get(feedback_id)

    def get_feedback_for_entity(self, entity_id: str) -> List[FeedbackSignal]:
        return [f for f in self._feedback.values() if f.entity_id == entity_id]

    # ---------- Adaptations ----------
    def store_adaptation(self, adaptation: AdaptationEvent) -> str:
        self._validator.validate_adaptation(adaptation)
        if not adaptation.id:
            adaptation.id = str(uuid.uuid4())
        if adaptation.id in self._adaptations:
            raise DuplicateEntityError(f"Adaptation '{adaptation.id}' already exists")
        self._adaptations[adaptation.id] = adaptation
        return adaptation.id

    def get_adaptation(self, adaptation_id: str) -> Optional[AdaptationEvent]:
        return self._adaptations.get(adaptation_id)

    def get_adaptations_by_lesson(self, lesson_id: str) -> List[AdaptationEvent]:
        # Assume lessons store adaptation IDs
        lesson = self._lessons.get(lesson_id)
        if not lesson:
            return []
        return [a for a in self._adaptations.values() if a.id in [getattr(a, 'id', None) for a in lesson.adaptations]]

    # ---------- Improvements ----------
    def store_improvement(self, improvement: ImprovementAction) -> str:
        if not improvement.id:
            improvement.id = str(uuid.uuid4())
        if improvement.id in self._improvements:
            raise DuplicateEntityError(f"Improvement '{improvement.id}' already exists")
        self._improvements[improvement.id] = improvement
        return improvement.id

    def get_improvement(self, improvement_id: str) -> Optional[ImprovementAction]:
        return self._improvements.get(improvement_id)

    # ---------- Knowledge Updates ----------
    def store_knowledge_update(self, update: KnowledgeUpdate) -> str:
        if not update.id:
            update.id = str(uuid.uuid4())
        if update.id in self._knowledge_updates:
            raise DuplicateEntityError(f"KnowledgeUpdate '{update.id}' already exists")
        self._knowledge_updates[update.id] = update
        return update.id

    def get_knowledge_update(self, update_id: str) -> Optional[KnowledgeUpdate]:
        return self._knowledge_updates.get(update_id)

    # ---------- Base Repository ----------
    def get(self, entity_id: str) -> Optional[Dict[str, Any]]:
        if entity_id in self._lessons:
            return self._lessons[entity_id].to_dict()
        if entity_id in self._feedback:
            return self._feedback[entity_id].to_dict()
        if entity_id in self._adaptations:
            return self._adaptations[entity_id].to_dict()
        if entity_id in self._improvements:
            return self._improvements[entity_id].to_dict()
        if entity_id in self._knowledge_updates:
            return self._knowledge_updates[entity_id].to_dict()
        return None

    def store(self, obj: Dict[str, Any]) -> str:
        obj_type = obj.get("type")
        if obj_type == "lesson":
            return self.store_lesson(Lesson(**obj))
        elif obj_type == "feedback":
            return self.store_feedback(FeedbackSignal(**obj))
        elif obj_type == "adaptation":
            return self.store_adaptation(AdaptationEvent(**obj))
        elif obj_type == "improvement":
            return self.store_improvement(ImprovementAction(**obj))
        elif obj_type == "knowledge_update":
            return self.store_knowledge_update(KnowledgeUpdate(**obj))
        else:
            raise ValueError(f"Unknown learning type: {obj_type}")

    def update(self, entity_id: str, changes: Dict[str, Any]) -> str:
        if entity_id in self._lessons:
            lesson = self._lessons[entity_id]
            for key, value in changes.items():
                if hasattr(lesson, key):
                    setattr(lesson, key, value)
            lesson.touch()
            return entity_id
        elif entity_id in self._feedback:
            feedback = self._feedback[entity_id]
            for key, value in changes.items():
                if hasattr(feedback, key):
                    setattr(feedback, key, value)
            feedback.touch()
            return entity_id
        else:
            raise EntityNotFoundError(f"Entity '{entity_id}' not found")

    def search(self, query: Dict[str, Any]) -> List[Dict[str, Any]]:
        domain = query.get("domain")
        results = []
        for lesson in self._lessons.values():
            if domain and lesson.domain != domain:
                continue
            results.append(lesson.to_dict())
        return results

    def delete(self, entity_id: str) -> bool:
        if entity_id in self._lessons:
            del self._lessons[entity_id]
            return True
        if entity_id in self._feedback:
            del self._feedback[entity_id]
            return True
        if entity_id in self._adaptations:
            del self._adaptations[entity_id]
            return True
        if entity_id in self._improvements:
            del self._improvements[entity_id]
            return True
        if entity_id in self._knowledge_updates:
            del self._knowledge_updates[entity_id]
            return True
        return False
