# repository/learning_memory/query_history_repository/repository.py
import uuid
import logging
from datetime import datetime
from typing import Dict, Any, List, Optional

from ...foundation.base import Repository
from ...foundation.exceptions import EntityNotFoundError, DuplicateEntityError

from .models import Query, Response, Feedback, AuditTrail
from .validators import QueryHistoryValidator

from kernel.events import EventBus
from kernel.lifecycle import HealthStatus

logger = logging.getLogger(__name__)


class QueryHistoryRepository(Repository):
    """Repository for query history, responses, feedback, and audit trails."""

    def __init__(self, event_bus: Optional[EventBus] = None, sector=None):
        super().__init__(event_bus=event_bus, sector=sector)
        self._queries: Dict[str, Query] = {}
        self._responses: Dict[str, Response] = {}
        self._feedback: Dict[str, Feedback] = {}
        self._audit: Dict[str, AuditTrail] = {}
        self._validator = QueryHistoryValidator()

    def start(self) -> None:
        self._initialized = True
        self._running = True
        logger.info("QueryHistoryRepository started")

    def stop(self) -> None:
        self._initialized = False
        self._running = False
        logger.info("QueryHistoryRepository stopped")

    def health(self) -> HealthStatus:
        return HealthStatus.HEALTHY if self._initialized else HealthStatus.UNHEALTHY

    # ---------- Queries ----------
    def log_query(self, query: Query) -> str:
        self._validator.validate_query(query)
        if not query.id:
            query.id = str(uuid.uuid4())
        if query.id in self._queries:
            raise DuplicateEntityError(f"Query '{query.id}' already exists")
        self._queries[query.id] = query
        self.publish_event(RepositoryEvent(
            repository_name="query_history",
            entity_id=query.id,
            event_type="created",
            payload={"user_id": query.user_id, "query_text": query.query_text[:50]},
        ))
        return query.id

    def get_query(self, query_id: str) -> Optional[Query]:
        return self._queries.get(query_id)

    def search_queries(
        self,
        user_id: Optional[str] = None,
        domain: Optional[str] = None,
        limit: int = 100,
    ) -> List[Query]:
        results = []
        for q in self._queries.values():
            if user_id and q.user_id != user_id:
                continue
            if domain and q.domain != domain:
                continue
            results.append(q)
        return results[-limit:]

    # ---------- Responses ----------
    def store_response(self, response: Response) -> str:
        self._validator.validate_response(response)
        # Ensure the referenced query exists
        if response.query_id not in self._queries:
            raise EntityNotFoundError(f"Query '{response.query_id}' not found")
        if not response.id:
            response.id = str(uuid.uuid4())
        if response.id in self._responses:
            raise DuplicateEntityError(f"Response '{response.id}' already exists")
        self._responses[response.id] = response
        return response.id

    def get_response(self, response_id: str) -> Optional[Response]:
        return self._responses.get(response_id)

    def get_responses_for_query(self, query_id: str) -> List[Response]:
        return [r for r in self._responses.values() if r.query_id == query_id]

    # ---------- Feedback ----------
    def store_feedback(self, feedback: Feedback) -> str:
        self._validator.validate_feedback(feedback)
        # Ensure the referenced response exists
        if feedback.response_id not in self._responses:
            raise EntityNotFoundError(f"Response '{feedback.response_id}' not found")
        if not feedback.id:
            feedback.id = str(uuid.uuid4())
        if feedback.id in self._feedback:
            raise DuplicateEntityError(f"Feedback '{feedback.id}' already exists")
        self._feedback[feedback.id] = feedback
        return feedback.id

    def get_feedback(self, feedback_id: str) -> Optional[Feedback]:
        return self._feedback.get(feedback_id)

    def get_feedback_for_response(self, response_id: str) -> List[Feedback]:
        return [f for f in self._feedback.values() if f.response_id == response_id]

    # ---------- Audit ----------
    def add_audit_entry(self, entry: AuditTrail) -> str:
        if not entry.id:
            entry.id = str(uuid.uuid4())
        if entry.id in self._audit:
            raise DuplicateEntityError(f"Audit entry '{entry.id}' already exists")
        self._audit[entry.id] = entry
        return entry.id

    def get_audit_trail(self, entity_id: str) -> List[AuditTrail]:
        return [a for a in self._audit.values() if a.entity_id == entity_id]

    # ---------- Base Repository ----------
    def get(self, entity_id: str) -> Optional[Dict[str, Any]]:
        if entity_id in self._queries:
            return self._queries[entity_id].to_dict()
        if entity_id in self._responses:
            return self._responses[entity_id].to_dict()
        if entity_id in self._feedback:
            return self._feedback[entity_id].to_dict()
        if entity_id in self._audit:
            return self._audit[entity_id].to_dict()
        return None

    def store(self, obj: Dict[str, Any]) -> str:
        obj_type = obj.get("type")
        if obj_type == "query":
            return self.log_query(Query(**obj))
        elif obj_type == "response":
            return self.store_response(Response(**obj))
        elif obj_type == "feedback":
            return self.store_feedback(Feedback(**obj))
        elif obj_type == "audit":
            return self.add_audit_entry(AuditTrail(**obj))
        else:
            raise ValueError(f"Unknown query history type: {obj_type}")

    def update(self, entity_id: str, changes: Dict[str, Any]) -> str:
        if entity_id in self._queries:
            query = self._queries[entity_id]
            for key, value in changes.items():
                if hasattr(query, key):
                    setattr(query, key, value)
            query.touch()
            return entity_id
        elif entity_id in self._responses:
            response = self._responses[entity_id]
            for key, value in changes.items():
                if hasattr(response, key):
                    setattr(response, key, value)
            response.touch()
            return entity_id
        else:
            raise EntityNotFoundError(f"Entity '{entity_id}' not found")

    def search(self, query: Dict[str, Any]) -> List[Dict[str, Any]]:
        user_id = query.get("user_id")
        domain = query.get("domain")
        limit = query.get("limit", 100)
        results = self.search_queries(user_id, domain, limit)
        return [r.to_dict() for r in results]

    def delete(self, entity_id: str) -> bool:
        if entity_id in self._queries:
            del self._queries[entity_id]
            return True
        if entity_id in self._responses:
            del self._responses[entity_id]
            return True
        if entity_id in self._feedback:
            del self._feedback[entity_id]
            return True
        if entity_id in self._audit:
            del self._audit[entity_id]
            return True
        return False
