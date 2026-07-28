# repository/decision_memory/decision_repository/repository.py
import uuid
import logging
from datetime import datetime
from typing import Dict, Any, List, Optional

from ...foundation.base import Repository
from ...foundation.exceptions import EntityNotFoundError, DuplicateEntityError
from ...foundation.events import RepositoryEvent

from .models import Decision, Recommendation, Scenario, Assumption, Approval, Outcome, DecisionLog
from .validators import DecisionValidator

from kernel.events import EventBus
from kernel.lifecycle import HealthStatus

logger = logging.getLogger(__name__)


class DecisionRepository(Repository):
    """Repository for decisions, recommendations, scenarios, approvals, and outcomes."""

    def __init__(self, event_bus: Optional[EventBus] = None, sector=None):
        super().__init__(event_bus=event_bus, sector=sector)
        self._decisions: Dict[str, Decision] = {}
        self._recommendations: Dict[str, Recommendation] = {}
        self._scenarios: Dict[str, Scenario] = {}
        self._validator = DecisionValidator()

    def start(self) -> None:
        self._initialized = True
        self._running = True
        logger.info("DecisionRepository started")

    def stop(self) -> None:
        self._initialized = False
        self._running = False
        logger.info("DecisionRepository stopped")

    def health(self) -> HealthStatus:
        return HealthStatus.HEALTHY if self._initialized else HealthStatus.UNHEALTHY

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

    def approve_recommendation(self, recommendation_id: str, approver: str) -> bool:
        rec = self._recommendations.get(recommendation_id)
        if not rec:
            raise EntityNotFoundError(f"Recommendation '{recommendation_id}' not found")
        rec.approved_by = approver
        rec.approved_at = datetime.now().isoformat()
        rec.touch()
        return True

    # ---------- Decisions ----------
    def store_decision(self, decision: Decision) -> str:
        self._validator.validate_decision(decision)
        if not decision.id:
            decision.id = str(uuid.uuid4())
        if decision.id in self._decisions:
            raise DuplicateEntityError(f"Decision '{decision.id}' already exists")
        self._decisions[decision.id] = decision
        self.publish_event(RepositoryEvent(
            repository_name="decision",
            entity_id=decision.id,
            event_type="created",
            payload={"question": decision.question, "domain": decision.domain},
        ))
        return decision.id

    def get_decision(self, decision_id: str) -> Optional[Decision]:
        return self._decisions.get(decision_id)

    def update_decision(self, decision_id: str, changes: Dict[str, Any]) -> str:
        decision = self._decisions.get(decision_id)
        if not decision:
            raise EntityNotFoundError(f"Decision '{decision_id}' not found")
        for key, value in changes.items():
            if hasattr(decision, key):
                setattr(decision, key, value)
        decision.touch()
        return decision_id

    def approve_decision(self, decision_id: str, approver: str) -> bool:
        decision = self._decisions.get(decision_id)
        if not decision:
            raise EntityNotFoundError(f"Decision '{decision_id}' not found")
        decision.status = "approved"
        decision.approved_by = approver
        decision.approved_at = datetime.now().isoformat()
        decision.touch()
        return True

    def add_outcome(self, decision_id: str, outcome: Outcome) -> str:
        decision = self._decisions.get(decision_id)
        if not decision:
            raise EntityNotFoundError(f"Decision '{decision_id}' not found")
        if not outcome.id:
            outcome.id = str(uuid.uuid4())
        decision.outcomes.append(outcome)
        decision.touch()
        return outcome.id

    def add_decision_log(self, decision_id: str, log: DecisionLog) -> str:
        decision = self._decisions.get(decision_id)
        if not decision:
            raise EntityNotFoundError(f"Decision '{decision_id}' not found")
        if not log.id:
            log.id = str(uuid.uuid4())
        decision.logs.append(log)
        decision.touch()
        return log.id

    def search_decisions(
        self,
        domain: Optional[str] = None,
        jurisdiction: Optional[str] = None,
        status: Optional[str] = None,
    ) -> List[Decision]:
        results = []
        for decision in self._decisions.values():
            if domain and decision.domain != domain:
                continue
            if jurisdiction and decision.jurisdiction != jurisdiction:
                continue
            if status and decision.status != status:
                continue
            results.append(decision)
        return results

    # ---------- Base Repository ----------
    def get(self, entity_id: str) -> Optional[Dict[str, Any]]:
        if entity_id in self._decisions:
            return self._decisions[entity_id].to_dict()
        if entity_id in self._recommendations:
            return self._recommendations[entity_id].to_dict()
        if entity_id in self._scenarios:
            return self._scenarios[entity_id].to_dict()
        return None

    def store(self, obj: Dict[str, Any]) -> str:
        obj_type = obj.get("type")
        if obj_type == "decision":
            return self.store_decision(Decision(**obj))
        elif obj_type == "recommendation":
            return self.store_recommendation(Recommendation(**obj))
        elif obj_type == "scenario":
            return self.store_scenario(Scenario(**obj))
        else:
            raise ValueError(f"Unknown decision type: {obj_type}")

    def update(self, entity_id: str, changes: Dict[str, Any]) -> str:
        if entity_id in self._decisions:
            return self.update_decision(entity_id, changes)
        elif entity_id in self._recommendations:
            rec = self._recommendations[entity_id]
            for key, value in changes.items():
                if hasattr(rec, key):
                    setattr(rec, key, value)
            rec.touch()
            return entity_id
        else:
            raise EntityNotFoundError(f"Entity '{entity_id}' not found")

    def search(self, query: Dict[str, Any]) -> List[Dict[str, Any]]:
        domain = query.get("domain")
        jurisdiction = query.get("jurisdiction")
        status = query.get("status")
        results = self.search_decisions(domain, jurisdiction, status)
        return [r.to_dict() for r in results]

    def delete(self, entity_id: str) -> bool:
        if entity_id in self._decisions:
            del self._decisions[entity_id]
            return True
        if entity_id in self._recommendations:
            del self._recommendations[entity_id]
            return True
        if entity_id in self._scenarios:
            del self._scenarios[entity_id]
            return True
        return False
