# repository/learning_memory/evaluation_repository/repository.py
import uuid
import logging
from typing import Dict, Any, List, Optional

from ...foundation.base import Repository
from ...foundation.exceptions import EntityNotFoundError, DuplicateEntityError
from ...foundation.events import RepositoryEvent

from .models import Evaluation, EvaluationMetric, LessonLearned, Recommendation
from .validators import EvaluationValidator

from kernel.events import EventBus
from kernel.lifecycle import HealthStatus

logger = logging.getLogger(__name__)


class EvaluationRepository(Repository):
    """Repository for evaluations, metrics, lessons, and recommendations."""

    def __init__(self, event_bus: Optional[EventBus] = None, sector=None):
        super().__init__(event_bus=event_bus, sector=sector)
        self._evaluations: Dict[str, Evaluation] = {}
        self._lessons: Dict[str, LessonLearned] = {}
        self._recommendations: Dict[str, Recommendation] = {}
        self._metrics: Dict[str, EvaluationMetric] = {}
        self._validator = EvaluationValidator()

    def start(self) -> None:
        self._initialized = True
        self._running = True
        logger.info("EvaluationRepository started")

    def stop(self) -> None:
        self._initialized = False
        self._running = False
        logger.info("EvaluationRepository stopped")

    def health(self) -> HealthStatus:
        return HealthStatus.HEALTHY if self._initialized else HealthStatus.UNHEALTHY

    # ---------- Metrics ----------
    def store_metric(self, metric: EvaluationMetric) -> str:
        if not metric.id:
            metric.id = str(uuid.uuid4())
        if metric.id in self._metrics:
            raise DuplicateEntityError(f"Metric '{metric.id}' already exists")
        self._metrics[metric.id] = metric
        return metric.id

    def get_metric(self, metric_id: str) -> Optional[EvaluationMetric]:
        return self._metrics.get(metric_id)

    # ---------- Recommendations ----------
    def store_recommendation(self, recommendation: Recommendation) -> str:
        self._validator.validate_recommendation(recommendation)
        if not recommendation.id:
            recommendation.id = str(uuid.uuid4())
        if recommendation.id in self._recommendations:
            raise DuplicateEntityError(f"Recommendation '{recommendation.id}' already exists")
        self._recommendations[recommendation.id] = recommendation
        return recommendation.id

    def get_recommendation(self, recommendation_id: str) -> Optional[Recommendation]:
        return self._recommendations.get(recommendation_id)

    def update_recommendation_status(self, recommendation_id: str, status: str) -> bool:
        rec = self._recommendations.get(recommendation_id)
        if not rec:
            raise EntityNotFoundError(f"Recommendation '{recommendation_id}' not found")
        rec.status = status
        rec.touch()
        return True

    # ---------- Lessons ----------
    def store_lesson(self, lesson: LessonLearned) -> str:
        self._validator.validate_lesson(lesson)
        if not lesson.id:
            lesson.id = str(uuid.uuid4())
        if lesson.id in self._lessons:
            raise DuplicateEntityError(f"Lesson '{lesson.id}' already exists")
        self._lessons[lesson.id] = lesson
        return lesson.id

    def get_lesson(self, lesson_id: str) -> Optional[LessonLearned]:
        return self._lessons.get(lesson_id)

    def search_lessons(self, domain: Optional[str] = None) -> List[LessonLearned]:
        results = []
        for lesson in self._lessons.values():
            if domain and lesson.domain != domain:
                continue
            results.append(lesson)
        return results

    # ---------- Evaluations ----------
    def store_evaluation(self, evaluation: Evaluation) -> str:
        self._validator.validate_evaluation(evaluation)
        if not evaluation.id:
            evaluation.id = str(uuid.uuid4())
        if evaluation.id in self._evaluations:
            raise DuplicateEntityError(f"Evaluation '{evaluation.id}' already exists")
        self._evaluations[evaluation.id] = evaluation
        self.publish_event(RepositoryEvent(
            repository_name="evaluation",
            entity_id=evaluation.id,
            event_type="created",
            payload={"title": evaluation.title, "domain": evaluation.domain},
        ))
        return evaluation.id

    def get_evaluation(self, evaluation_id: str) -> Optional[Evaluation]:
        return self._evaluations.get(evaluation_id)

    def update_evaluation(self, evaluation_id: str, changes: Dict[str, Any]) -> str:
        evaluation = self._evaluations.get(evaluation_id)
        if not evaluation:
            raise EntityNotFoundError(f"Evaluation '{evaluation_id}' not found")
        for key, value in changes.items():
            if hasattr(evaluation, key):
                setattr(evaluation, key, value)
        evaluation.touch()
        return evaluation_id

    def add_metric_to_evaluation(self, evaluation_id: str, metric: EvaluationMetric) -> str:
        evaluation = self._evaluations.get(evaluation_id)
        if not evaluation:
            raise EntityNotFoundError(f"Evaluation '{evaluation_id}' not found")
        if not metric.id:
            metric.id = str(uuid.uuid4())
        evaluation.metrics.append(metric)
        evaluation.touch()
        return metric.id

    def complete_evaluation(self, evaluation_id: str) -> bool:
        evaluation = self._evaluations.get(evaluation_id)
        if not evaluation:
            raise EntityNotFoundError(f"Evaluation '{evaluation_id}' not found")
        evaluation.status = "completed"
        evaluation.touch()
        return True

    def search_evaluations(
        self,
        domain: Optional[str] = None,
        evaluation_type: Optional[str] = None,
        status: Optional[str] = None,
    ) -> List[Evaluation]:
        results = []
        for evaluation in self._evaluations.values():
            if domain and evaluation.domain != domain:
                continue
            if evaluation_type and evaluation.evaluation_type != evaluation_type:
                continue
            if status and evaluation.status != status:
                continue
            results.append(evaluation)
        return results

    # ---------- Base Repository ----------
    def get(self, entity_id: str) -> Optional[Dict[str, Any]]:
        if entity_id in self._evaluations:
            return self._evaluations[entity_id].to_dict()
        if entity_id in self._lessons:
            return self._lessons[entity_id].to_dict()
        if entity_id in self._recommendations:
            return self._recommendations[entity_id].to_dict()
        if entity_id in self._metrics:
            return self._metrics[entity_id].to_dict()
        return None

    def store(self, obj: Dict[str, Any]) -> str:
        obj_type = obj.get("type")
        if obj_type == "evaluation":
            return self.store_evaluation(Evaluation(**obj))
        elif obj_type == "lesson":
            return self.store_lesson(LessonLearned(**obj))
        elif obj_type == "recommendation":
            return self.store_recommendation(Recommendation(**obj))
        elif obj_type == "metric":
            return self.store_metric(EvaluationMetric(**obj))
        else:
            raise ValueError(f"Unknown evaluation type: {obj_type}")

    def update(self, entity_id: str, changes: Dict[str, Any]) -> str:
        if entity_id in self._evaluations:
            return self.update_evaluation(entity_id, changes)
        elif entity_id in self._lessons:
            lesson = self._lessons[entity_id]
            for key, value in changes.items():
                if hasattr(lesson, key):
                    setattr(lesson, key, value)
            lesson.touch()
            return entity_id
        else:
            raise EntityNotFoundError(f"Entity '{entity_id}' not found")

    def search(self, query: Dict[str, Any]) -> List[Dict[str, Any]]:
        domain = query.get("domain")
        eval_type = query.get("evaluation_type")
        status = query.get("status")
        results = self.search_evaluations(domain, eval_type, status)
        return [r.to_dict() for r in results]

    def delete(self, entity_id: str) -> bool:
        if entity_id in self._evaluations:
            del self._evaluations[entity_id]
            return True
        if entity_id in self._lessons:
            del self._lessons[entity_id]
            return True
        if entity_id in self._recommendations:
            del self._recommendations[entity_id]
            return True
        if entity_id in self._metrics:
            del self._metrics[entity_id]
            return True
        return False
