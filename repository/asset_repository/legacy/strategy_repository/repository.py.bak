# repository/decision_memory/strategy_repository/repository.py
import uuid
import logging
from typing import Dict, Any, List, Optional

from ...foundation.base import Repository
from ...foundation.exceptions import EntityNotFoundError, DuplicateEntityError
from ...foundation.events import RepositoryEvent

from .models import Strategy, TheoryOfChange, Indicator, Framework
from .validators import StrategyValidator

from kernel.events import EventBus
from kernel.lifecycle import HealthStatus

logger = logging.getLogger(__name__)


class StrategyRepository(Repository):
    """Repository for strategies, theories of change, frameworks, and indicators."""

    def __init__(self, event_bus: Optional[EventBus] = None, sector=None):
        super().__init__(event_bus=event_bus, sector=sector)
        self._strategies: Dict[str, Strategy] = {}
        self._theories: Dict[str, TheoryOfChange] = {}
        self._indicators: Dict[str, Indicator] = {}
        self._frameworks: Dict[str, Framework] = {}
        self._validator = StrategyValidator()

    def start(self) -> None:
        self._initialized = True
        self._running = True
        logger.info("StrategyRepository started")

    def stop(self) -> None:
        self._initialized = False
        self._running = False
        logger.info("StrategyRepository stopped")

    def health(self) -> HealthStatus:
        return HealthStatus.HEALTHY if self._initialized else HealthStatus.UNHEALTHY

    # ---------- Frameworks ----------
    def store_framework(self, framework: Framework) -> str:
        self._validator.validate_framework(framework)
        if not framework.id:
            framework.id = str(uuid.uuid4())
        if framework.id in self._frameworks:
            raise DuplicateEntityError(f"Framework '{framework.id}' already exists")
        self._frameworks[framework.id] = framework
        return framework.id

    def get_framework(self, framework_id: str) -> Optional[Framework]:
        return self._frameworks.get(framework_id)

    # ---------- Indicators ----------
    def store_indicator(self, indicator: Indicator) -> str:
        self._validator.validate_indicator(indicator)
        if not indicator.id:
            indicator.id = str(uuid.uuid4())
        if indicator.id in self._indicators:
            raise DuplicateEntityError(f"Indicator '{indicator.id}' already exists")
        self._indicators[indicator.id] = indicator
        return indicator.id

    def get_indicator(self, indicator_id: str) -> Optional[Indicator]:
        return self._indicators.get(indicator_id)

    # ---------- Theories of Change ----------
    def store_theory_of_change(self, theory: TheoryOfChange) -> str:
        self._validator.validate_theory_of_change(theory)
        if not theory.id:
            theory.id = str(uuid.uuid4())
        if theory.id in self._theories:
            raise DuplicateEntityError(f"Theory of Change '{theory.id}' already exists")
        self._theories[theory.id] = theory
        return theory.id

    def get_theory_of_change(self, theory_id: str) -> Optional[TheoryOfChange]:
        return self._theories.get(theory_id)

    # ---------- Strategies ----------
    def store_strategy(self, strategy: Strategy) -> str:
        self._validator.validate_strategy(strategy)
        if not strategy.id:
            strategy.id = str(uuid.uuid4())
        if strategy.id in self._strategies:
            raise DuplicateEntityError(f"Strategy '{strategy.id}' already exists")
        self._strategies[strategy.id] = strategy
        self.publish_event(RepositoryEvent(
            repository_name="strategy",
            entity_id=strategy.id,
            event_type="created",
            payload={"title": strategy.title, "domain": strategy.domain},
        ))
        return strategy.id

    def get_strategy(self, strategy_id: str) -> Optional[Strategy]:
        return self._strategies.get(strategy_id)

    def update_strategy(self, strategy_id: str, changes: Dict[str, Any]) -> str:
        strategy = self._strategies.get(strategy_id)
        if not strategy:
            raise EntityNotFoundError(f"Strategy '{strategy_id}' not found")
        for key, value in changes.items():
            if hasattr(strategy, key):
                setattr(strategy, key, value)
        strategy.touch()
        return strategy_id

    def approve_strategy(self, strategy_id: str, approver: str) -> bool:
        strategy = self._strategies.get(strategy_id)
        if not strategy:
            raise EntityNotFoundError(f"Strategy '{strategy_id}' not found")
        strategy.status = "approved"
        strategy.approved_by = approver
        strategy.approved_at = str(datetime.now())
        strategy.touch()
        return True

    def search_strategies(
        self,
        domain: Optional[str] = None,
        jurisdiction: Optional[str] = None,
        status: Optional[str] = None,
    ) -> List[Strategy]:
        results = []
        for strategy in self._strategies.values():
            if domain and strategy.domain != domain:
                continue
            if jurisdiction and strategy.jurisdiction != jurisdiction:
                continue
            if status and strategy.status != status:
                continue
            results.append(strategy)
        return results

    # ---------- Base Repository ----------
    def get(self, entity_id: str) -> Optional[Dict[str, Any]]:
        if entity_id in self._strategies:
            return self._strategies[entity_id].to_dict()
        if entity_id in self._theories:
            return self._theories[entity_id].to_dict()
        if entity_id in self._indicators:
            return self._indicators[entity_id].to_dict()
        if entity_id in self._frameworks:
            return self._frameworks[entity_id].to_dict()
        return None

    def store(self, obj: Dict[str, Any]) -> str:
        obj_type = obj.get("type")
        if obj_type == "strategy":
            return self.store_strategy(Strategy(**obj))
        elif obj_type == "theory_of_change":
            return self.store_theory_of_change(TheoryOfChange(**obj))
        elif obj_type == "indicator":
            return self.store_indicator(Indicator(**obj))
        elif obj_type == "framework":
            return self.store_framework(Framework(**obj))
        else:
            raise ValueError(f"Unknown strategy type: {obj_type}")

    def update(self, entity_id: str, changes: Dict[str, Any]) -> str:
        if entity_id in self._strategies:
            return self.update_strategy(entity_id, changes)
        elif entity_id in self._theories:
            theory = self._theories[entity_id]
            for key, value in changes.items():
                if hasattr(theory, key):
                    setattr(theory, key, value)
            theory.touch()
            return entity_id
        else:
            raise EntityNotFoundError(f"Entity '{entity_id}' not found")

    def search(self, query: Dict[str, Any]) -> List[Dict[str, Any]]:
        domain = query.get("domain")
        jurisdiction = query.get("jurisdiction")
        status = query.get("status")
        results = self.search_strategies(domain, jurisdiction, status)
        return [r.to_dict() for r in results]

    def delete(self, entity_id: str) -> bool:
        if entity_id in self._strategies:
            del self._strategies[entity_id]
            return True
        if entity_id in self._theories:
            del self._theories[entity_id]
            return True
        if entity_id in self._indicators:
            del self._indicators[entity_id]
            return True
        if entity_id in self._frameworks:
            del self._frameworks[entity_id]
            return True
        return False
