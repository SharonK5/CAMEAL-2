# repository/data_memory/research_repository/repository.py
import uuid
import logging
from typing import Dict, Any, List, Optional

from ...foundation.base import Repository
from ...foundation.exceptions import EntityNotFoundError, DuplicateEntityError
from ...foundation.events import RepositoryEvent

from .models import ResearchQuestion, LiteratureReview, Publication, Citation

from kernel.events import EventBus
from kernel.lifecycle import HealthStatus

logger = logging.getLogger(__name__)


class ResearchRepository(Repository):
    """
    Repository for research artifacts: questions, literature, publications, citations.
    """

    def __init__(
        self,
        event_bus: Optional[EventBus] = None,
        sector=None,
    ):
        super().__init__(event_bus=event_bus, sector=sector)
        self._questions: Dict[str, ResearchQuestion] = {}
        self._reviews: Dict[str, LiteratureReview] = {}
        self._publications: Dict[str, Publication] = {}
        self._citations: Dict[str, Citation] = {}

    def start(self) -> None:
        self._initialized = True
        self._running = True
        logger.info("ResearchRepository started")

    def stop(self) -> None:
        self._initialized = False
        self._running = False
        logger.info("ResearchRepository stopped")

    def health(self) -> HealthStatus:
        return HealthStatus.HEALTHY if self._initialized else HealthStatus.UNHEALTHY

    # ---------- Research Questions ----------
    def add_question(self, question: ResearchQuestion) -> str:
        if question.id in self._questions:
            raise DuplicateEntityError(f"Question '{question.id}' already exists")
        self._questions[question.id] = question
        return question.id

    def get_question(self, question_id: str) -> Optional[ResearchQuestion]:
        return self._questions.get(question_id)

    def list_questions(self, domain: Optional[str] = None) -> List[ResearchQuestion]:
        if domain:
            return [q for q in self._questions.values() if q.domain == domain]
        return list(self._questions.values())

    # ---------- Literature Reviews ----------
    def add_review(self, review: LiteratureReview) -> str:
        if review.id in self._reviews:
            raise DuplicateEntityError(f"Review '{review.id}' already exists")
        self._reviews[review.id] = review
        return review.id

    def get_review(self, review_id: str) -> Optional[LiteratureReview]:
        return self._reviews.get(review_id)

    def search_reviews(self, query: str) -> List[LiteratureReview]:
        results = []
        for r in self._reviews.values():
            if query.lower() in r.title.lower() or query.lower() in r.abstract.lower():
                results.append(r)
        return results

    # ---------- Publications ----------
    def add_publication(self, publication: Publication) -> str:
        if publication.id in self._publications:
            raise DuplicateEntityError(f"Publication '{publication.id}' already exists")
        self._publications[publication.id] = publication
        return publication.id

    def get_publication(self, pub_id: str) -> Optional[Publication]:
        return self._publications.get(pub_id)

    def search_publications(self, query: str) -> List[Publication]:
        results = []
        for p in self._publications.values():
            if query.lower() in p.title.lower() or query.lower() in p.abstract.lower():
                results.append(p)
        return results

    # ---------- Citations ----------
    def add_citation(self, citation: Citation) -> str:
        if citation.id in self._citations:
            raise DuplicateEntityError(f"Citation '{citation.id}' already exists")
        self._citations[citation.id] = citation
        return citation.id

    def get_citations(self, entity_id: str) -> List[Citation]:
        return [c for c in self._citations.values() if c.citing_id == entity_id or c.cited_id == entity_id]

    # ---------- Base Repository ----------
    def get(self, entity_id: str) -> Optional[Dict[str, Any]]:
        if entity_id in self._questions:
            return self._questions[entity_id].to_dict()
        if entity_id in self._reviews:
            return self._reviews[entity_id].to_dict()
        if entity_id in self._publications:
            return self._publications[entity_id].to_dict()
        if entity_id in self._citations:
            return self._citations[entity_id].to_dict()
        return None

    def store(self, obj: Dict[str, Any]) -> str:
        obj_type = obj.get("type")
        if obj_type == "question":
            return self.add_question(ResearchQuestion(**obj))
        elif obj_type == "review":
            return self.add_review(LiteratureReview(**obj))
        elif obj_type == "publication":
            return self.add_publication(Publication(**obj))
        elif obj_type == "citation":
            return self.add_citation(Citation(**obj))
        else:
            raise ValueError(f"Unknown research type: {obj_type}")

    def update(self, entity_id: str, changes: Dict[str, Any]) -> str:
        # Try each dictionary
        if entity_id in self._questions:
            for key, value in changes.items():
                if hasattr(self._questions[entity_id], key):
                    setattr(self._questions[entity_id], key, value)
            self._questions[entity_id].touch()
            return entity_id
        elif entity_id in self._reviews:
            for key, value in changes.items():
                if hasattr(self._reviews[entity_id], key):
                    setattr(self._reviews[entity_id], key, value)
            self._reviews[entity_id].touch()
            return entity_id
        elif entity_id in self._publications:
            for key, value in changes.items():
                if hasattr(self._publications[entity_id], key):
                    setattr(self._publications[entity_id], key, value)
            self._publications[entity_id].touch()
            return entity_id
        else:
            raise EntityNotFoundError(f"Entity '{entity_id}' not found in research repository")

    def search(self, query: Dict[str, Any]) -> List[Dict[str, Any]]:
        results = []
        text = query.get("text", "")
        if text:
            # Search across reviews and publications
            for r in self._reviews.values():
                if text.lower() in r.title.lower() or text.lower() in r.abstract.lower():
                    results.append(r.to_dict())
            for p in self._publications.values():
                if text.lower() in p.title.lower() or text.lower() in p.abstract.lower():
                    results.append(p.to_dict())
        return results

    def delete(self, entity_id: str) -> bool:
        if entity_id in self._questions:
            del self._questions[entity_id]
            return True
        if entity_id in self._reviews:
            del self._reviews[entity_id]
            return True
        if entity_id in self._publications:
            del self._publications[entity_id]
            return True
        if entity_id in self._citations:
            del self._citations[entity_id]
            return True
        return False
