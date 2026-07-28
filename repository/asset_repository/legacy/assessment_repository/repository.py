# repository/intelligence_memory/assessment_repository/repository.py
import uuid
import logging
from typing import Dict, Any, List, Optional

from ...foundation.base import Repository
from ...foundation.exceptions import EntityNotFoundError, DuplicateEntityError
from ...foundation.events import RepositoryEvent

from .models import Assessment, AssessmentResult, AssessmentFramework, ScoringModel, AssessmentType, AssessmentStatus
from .validators import AssessmentValidator

from kernel.events import EventBus
from kernel.lifecycle import HealthStatus

logger = logging.getLogger(__name__)


class AssessmentRepository(Repository):
    """
    Repository for assessments: baseline, risk, capacity, impact, vulnerability.
    """

    def __init__(
        self,
        event_bus: Optional[EventBus] = None,
        sector=None,
    ):
        super().__init__(event_bus=event_bus, sector=sector)
        self._assessments: Dict[str, Assessment] = {}
        self._frameworks: Dict[str, AssessmentFramework] = {}
        self._scoring_models: Dict[str, ScoringModel] = {}
        self._validator = AssessmentValidator()

    def start(self) -> None:
        self._initialized = True
        self._running = True
        logger.info("AssessmentRepository started")

    def stop(self) -> None:
        self._initialized = False
        self._running = False
        logger.info("AssessmentRepository stopped")

    def health(self) -> HealthStatus:
        return HealthStatus.HEALTHY if self._initialized else HealthStatus.UNHEALTHY

    # ---------- Frameworks ----------
    def store_framework(self, framework: AssessmentFramework) -> str:
        if not framework.id:
            framework.id = str(uuid.uuid4())
        self._frameworks[framework.id] = framework
        return framework.id

    def get_framework(self, framework_id: str) -> Optional[AssessmentFramework]:
        return self._frameworks.get(framework_id)

    # ---------- Scoring Models ----------
    def store_scoring_model(self, model: ScoringModel) -> str:
        if not model.id:
            model.id = str(uuid.uuid4())
        self._scoring_models[model.id] = model
        return model.id

    def get_scoring_model(self, model_id: str) -> Optional[ScoringModel]:
        return self._scoring_models.get(model_id)

    # ---------- Assessments ----------
    def store_assessment(self, assessment: Assessment) -> str:
        self._validator.validate_assessment(assessment)

        if not assessment.id:
            assessment.id = str(uuid.uuid4())

        if assessment.id in self._assessments:
            raise DuplicateEntityError(f"Assessment '{assessment.id}' already exists")

        self._assessments[assessment.id] = assessment

        self.publish_event(RepositoryEvent(
            repository_name="assessment",
            entity_id=assessment.id,
            event_type="created",
            payload={"title": assessment.title, "type": assessment.assessment_type.value},
        ))

        return assessment.id

    def get_assessment(self, assessment_id: str) -> Optional[Assessment]:
        return self._assessments.get(assessment_id)

    def update_assessment(self, assessment_id: str, changes: Dict[str, Any]) -> str:
        assessment = self._assessments.get(assessment_id)
        if not assessment:
            raise EntityNotFoundError(f"Assessment '{assessment_id}' not found")

        for key, value in changes.items():
            if hasattr(assessment, key):
                setattr(assessment, key, value)
        assessment.touch()
        return assessment_id

    def add_result(self, assessment_id: str, result: AssessmentResult) -> bool:
        assessment = self._assessments.get(assessment_id)
        if not assessment:
            raise EntityNotFoundError(f"Assessment '{assessment_id}' not found")

        self._validator.validate_result(result)

        if not result.id:
            result.id = str(uuid.uuid4())

        assessment.results.append(result)
        assessment.touch()
        return True

    def search_assessments(
        self,
        domain: Optional[str] = None,
        assessment_type: Optional[AssessmentType] = None,
        jurisdiction: Optional[str] = None,
        location: Optional[str] = None,
        status: Optional[AssessmentStatus] = None,
    ) -> List[Assessment]:
        results = []
        for assessment in self._assessments.values():
            if domain and assessment.domain != domain:
                continue
            if assessment_type and assessment.assessment_type != assessment_type:
                continue
            if jurisdiction and assessment.jurisdiction != jurisdiction:
                continue
            if location and assessment.location != location:
                continue
            if status and assessment.status != status:
                continue
            results.append(assessment)
        return results

    # ---------- Base Repository ----------
    def get(self, entity_id: str) -> Optional[Dict[str, Any]]:
        assessment = self.get_assessment(entity_id)
        if assessment:
            return assessment.to_dict()
        framework = self.get_framework(entity_id)
        if framework:
            return framework.to_dict()
        model = self.get_scoring_model(entity_id)
        if model:
            return model.to_dict()
        return None

    def store(self, obj: Dict[str, Any]) -> str:
        obj_type = obj.get("type")
        if obj_type == "assessment":
            return self.store_assessment(Assessment(**obj))
        elif obj_type == "framework":
            return self.store_framework(AssessmentFramework(**obj))
        elif obj_type == "scoring_model":
            return self.store_scoring_model(ScoringModel(**obj))
        else:
            raise ValueError(f"Unknown assessment type: {obj_type}")

    def update(self, entity_id: str, changes: Dict[str, Any]) -> str:
        if entity_id in self._assessments:
            return self.update_assessment(entity_id, changes)
        elif entity_id in self._frameworks:
            framework = self._frameworks[entity_id]
            for key, value in changes.items():
                if hasattr(framework, key):
                    setattr(framework, key, value)
            framework.touch()
            return entity_id
        else:
            raise EntityNotFoundError(f"Entity '{entity_id}' not found")

    def search(self, query: Dict[str, Any]) -> List[Dict[str, Any]]:
        domain = query.get("domain")
        assessment_type = query.get("assessment_type")
        jurisdiction = query.get("jurisdiction")
        location = query.get("location")
        status = query.get("status")
        results = self.search_assessments(domain, assessment_type, jurisdiction, location, status)
        return [r.to_dict() for r in results]

    def delete(self, entity_id: str) -> bool:
        if entity_id in self._assessments:
            del self._assessments[entity_id]
            return True
        if entity_id in self._frameworks:
            del self._frameworks[entity_id]
            return True
        if entity_id in self._scoring_models:
            del self._scoring_models[entity_id]
            return True
        return False
