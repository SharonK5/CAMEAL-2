# repository/intelligence_memory/analytics_repository/repository.py
import uuid
import logging
from typing import Dict, Any, List, Optional

from ...foundation.base import Repository
from ...foundation.exceptions import EntityNotFoundError, DuplicateEntityError
from ...foundation.events import RepositoryEvent

from .models import (
    Analysis,
    AnalysisResult,
    PredictionResult,
    Scenario,
    Insight,
    InsightStatus,
    AnalysisType,
)
from .validators import AnalyticsValidator

from kernel.events import EventBus
from kernel.lifecycle import HealthStatus

logger = logging.getLogger(__name__)


class AnalyticsRepository(Repository):
    """
    Repository for analytical outputs (descriptive, diagnostic, predictive, prescriptive).
    """

    def __init__(
        self,
        event_bus: Optional[EventBus] = None,
        sector=None,
    ):
        super().__init__(event_bus=event_bus, sector=sector)
        self._analyses: Dict[str, Analysis] = {}
        self._predictions: Dict[str, PredictionResult] = {}
        self._scenarios: Dict[str, Scenario] = {}
        self._insights: Dict[str, Insight] = {}
        self._validator = AnalyticsValidator()

    def start(self) -> None:
        self._initialized = True
        self._running = True
        logger.info("AnalyticsRepository started")

    def stop(self) -> None:
        self._initialized = False
        self._running = False
        logger.info("AnalyticsRepository stopped")

    def health(self) -> HealthStatus:
        return HealthStatus.HEALTHY if self._initialized else HealthStatus.UNHEALTHY

    # ---------- Analysis ----------
    def store_analysis(self, analysis: Analysis) -> str:
        self._validator.validate_analysis(analysis)
        if not analysis.id:
            analysis.id = str(uuid.uuid4())
        if analysis.id in self._analyses:
            raise DuplicateEntityError(f"Analysis '{analysis.id}' already exists")
        self._analyses[analysis.id] = analysis
        self.publish_event(RepositoryEvent(
            repository_name="analytics",
            entity_id=analysis.id,
            event_type="created",
            payload={"title": analysis.title, "type": analysis.analysis_type.value},
        ))
        return analysis.id

    def get_analysis(self, analysis_id: str) -> Optional[Analysis]:
        return self._analyses.get(analysis_id)

    def update_analysis(self, analysis_id: str, changes: Dict[str, Any]) -> str:
        analysis = self._analyses.get(analysis_id)
        if not analysis:
            raise EntityNotFoundError(f"Analysis '{analysis_id}' not found")
        for key, value in changes.items():
            if hasattr(analysis, key):
                setattr(analysis, key, value)
        analysis.touch()
        return analysis_id

    def search_analyses(
        self,
        domain: Optional[str] = None,
        analysis_type: Optional[AnalysisType] = None,
        jurisdiction: Optional[str] = None,
        location: Optional[str] = None,
    ) -> List[Analysis]:
        results = []
        for analysis in self._analyses.values():
            if domain and analysis.domain != domain:
                continue
            if analysis_type and analysis.analysis_type != analysis_type:
                continue
            if jurisdiction and analysis.jurisdiction != jurisdiction:
                continue
            if location and analysis.location != location:
                continue
            results.append(analysis)
        return results

    # ---------- Predictions ----------
    def store_prediction(self, prediction: PredictionResult) -> str:
        self._validator.validate_prediction(prediction)
        if not prediction.id:
            prediction.id = str(uuid.uuid4())
        if prediction.id in self._predictions:
            raise DuplicateEntityError(f"Prediction '{prediction.id}' already exists")
        self._predictions[prediction.id] = prediction
        return prediction.id

    def get_prediction(self, prediction_id: str) -> Optional[PredictionResult]:
        return self._predictions.get(prediction_id)

    def get_predictions_for_analysis(self, analysis_id: str) -> List[PredictionResult]:
        return [p for p in self._predictions.values() if p.analysis_id == analysis_id]

    # ---------- Scenarios ----------
    def store_scenario(self, scenario: Scenario) -> str:
        self._validator.validate_scenario(scenario)
        if not scenario.id:
            scenario.id = str(uuid.uuid4())
        if scenario.id in self._scenarios:
            raise DuplicateEntityError(f"Scenario '{scenario.id}' already exists")
        self._scenarios[scenario.id] = scenario
        return scenario.id

    def get_scenario(self, scenario_id: str) -> Optional[Scenario]:
        return self._scenarios.get(scenario_id)

    def search_scenarios(self, domain: Optional[str] = None) -> List[Scenario]:
        return [s for s in self._scenarios.values() if not domain or s.domain == domain]

    # ---------- Insights ----------
    def store_insight(self, insight: Insight) -> str:
        self._validator.validate_insight(insight)
        if not insight.id:
            insight.id = str(uuid.uuid4())
        if insight.id in self._insights:
            raise DuplicateEntityError(f"Insight '{insight.id}' already exists")
        self._insights[insight.id] = insight
        return insight.id

    def get_insight(self, insight_id: str) -> Optional[Insight]:
        return self._insights.get(insight_id)

    def update_insight_status(self, insight_id: str, status: InsightStatus) -> bool:
        insight = self._insights.get(insight_id)
        if not insight:
            raise EntityNotFoundError(f"Insight '{insight_id}' not found")
        insight.status = status
        insight.touch()
        return True

    def get_insights_for_analysis(self, analysis_id: str) -> List[Insight]:
        return [i for i in self._insights.values() if analysis_id in i.analysis_ids]

    # ---------- Base Repository ----------
    def get(self, entity_id: str) -> Optional[Dict[str, Any]]:
        if entity_id in self._analyses:
            return self._analyses[entity_id].to_dict()
        if entity_id in self._predictions:
            return self._predictions[entity_id].to_dict()
        if entity_id in self._scenarios:
            return self._scenarios[entity_id].to_dict()
        if entity_id in self._insights:
            return self._insights[entity_id].to_dict()
        return None

    def store(self, obj: Dict[str, Any]) -> str:
        obj_type = obj.get("type")
        if obj_type == "analysis":
            return self.store_analysis(Analysis(**obj))
        elif obj_type == "prediction":
            return self.store_prediction(PredictionResult(**obj))
        elif obj_type == "scenario":
            return self.store_scenario(Scenario(**obj))
        elif obj_type == "insight":
            return self.store_insight(Insight(**obj))
        else:
            raise ValueError(f"Unknown analytics type: {obj_type}")

    def update(self, entity_id: str, changes: Dict[str, Any]) -> str:
        if entity_id in self._analyses:
            return self.update_analysis(entity_id, changes)
        elif entity_id in self._predictions:
            pred = self._predictions[entity_id]
            for key, value in changes.items():
                if hasattr(pred, key):
                    setattr(pred, key, value)
            pred.touch()
            return entity_id
        elif entity_id in self._insights:
            insight = self._insights[entity_id]
            for key, value in changes.items():
                if hasattr(insight, key):
                    setattr(insight, key, value)
            insight.touch()
            return entity_id
        else:
            raise EntityNotFoundError(f"Entity '{entity_id}' not found")

    def search(self, query: Dict[str, Any]) -> List[Dict[str, Any]]:
        domain = query.get("domain")
        analysis_type = query.get("analysis_type")
        jurisdiction = query.get("jurisdiction")
        location = query.get("location")
        results = self.search_analyses(domain, analysis_type, jurisdiction, location)
        return [r.to_dict() for r in results]

    def delete(self, entity_id: str) -> bool:
        if entity_id in self._analyses:
            del self._analyses[entity_id]
            return True
        if entity_id in self._predictions:
            del self._predictions[entity_id]
            return True
        if entity_id in self._scenarios:
            del self._scenarios[entity_id]
            return True
        if entity_id in self._insights:
            del self._insights[entity_id]
            return True
        return False
