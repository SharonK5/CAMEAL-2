# repository/data_memory/knowledge_repository/repository.py
import logging
from typing import Dict, Any, List, Optional

from ...foundation.base import Repository
from ...foundation.exceptions import EntityNotFoundError, DuplicateEntityError
from ...foundation.events import KnowledgeUpdated

from .models import Concept, KnowledgeEntity, Policy, Framework
from .ontology import OntologyManager

from kernel.events import EventBus
from kernel.lifecycle import HealthStatus

logger = logging.getLogger(__name__)


class KnowledgeRepository(Repository):
    """
    Repository for domain knowledge: concepts, entities, policies, frameworks.
    """

    def __init__(
        self,
        event_bus: Optional[EventBus] = None,
        sector=None,
    ):
        super().__init__(event_bus=event_bus, sector=sector)
        self._concepts: Dict[str, Concept] = {}
        self._entities: Dict[str, KnowledgeEntity] = {}
        self._policies: Dict[str, Policy] = {}
        self._frameworks: Dict[str, Framework] = {}
        self._ontology = OntologyManager()

    def start(self) -> None:
        self._initialized = True
        self._running = True
        logger.info("KnowledgeRepository started")

    def stop(self) -> None:
        self._initialized = False
        self._running = False
        logger.info("KnowledgeRepository stopped")

    def health(self) -> HealthStatus:
        return HealthStatus.HEALTHY if self._initialized else HealthStatus.UNHEALTHY

    # ---------- Concept Operations ----------
    def store_concept(self, concept: Concept) -> str:
        if concept.id in self._concepts:
            raise DuplicateEntityError(f"Concept '{concept.id}' already exists")
        self._concepts[concept.id] = concept
        self._publish_knowledge_updated("concept", concept.id)
        return concept.id

    def get_concept(self, concept_id: str) -> Optional[Concept]:
        return self._concepts.get(concept_id)

    def search_concepts(self, query_text: str) -> List[Concept]:
        results = []
        for c in self._concepts.values():
            if query_text.lower() in c.name.lower() or query_text.lower() in c.description.lower():
                results.append(c)
        return results

    # ---------- Entity Operations ----------
    def store_entity(self, entity: KnowledgeEntity) -> str:
        if entity.id in self._entities:
            raise DuplicateEntityError(f"Entity '{entity.id}' already exists")
        self._entities[entity.id] = entity
        # Add to ontology if relations exist
        for relation in entity.relations:
            target = relation.get("target")
            rel_type = relation.get("type")
            if target and rel_type:
                self._ontology.add_relation(entity.id, target, rel_type)
        self._publish_knowledge_updated("entity", entity.id)
        return entity.id

    def get_entity(self, entity_id: str) -> Optional[KnowledgeEntity]:
        return self._entities.get(entity_id)

    # ---------- Policy Operations ----------
    def store_policy(self, policy: Policy) -> str:
        if policy.id in self._policies:
            raise DuplicateEntityError(f"Policy '{policy.id}' already exists")
        self._policies[policy.id] = policy
        self._publish_knowledge_updated("policy", policy.id)
        return policy.id

    def get_policy(self, policy_id: str) -> Optional[Policy]:
        return self._policies.get(policy_id)

    def search_policies(self, query: Dict[str, Any]) -> List[Policy]:
        results = []
        for p in self._policies.values():
            match = True
            for key, value in query.items():
                if key == "domain":
                    if p.domain != value:
                        match = False
                elif key == "jurisdiction":
                    if p.jurisdiction != value:
                        match = False
                elif key == "text":
                    if value.lower() not in p.title.lower() and value.lower() not in p.summary.lower():
                        match = False
                else:
                    match = False
            if match:
                results.append(p)
        return results

    # ---------- Framework Operations ----------
    def store_framework(self, framework: Framework) -> str:
        if framework.id in self._frameworks:
            raise DuplicateEntityError(f"Framework '{framework.id}' already exists")
        self._frameworks[framework.id] = framework
        self._publish_knowledge_updated("framework", framework.id)
        return framework.id

    def get_framework(self, framework_id: str) -> Optional[Framework]:
        return self._frameworks.get(framework_id)

    # ---------- Ontology ----------
    def add_relation(self, source_id: str, target_id: str, relation_type: str) -> None:
        """Add a relation between two knowledge objects."""
        self._ontology.add_relation(source_id, target_id, relation_type)
        # Update the source entity if it exists
        if source_id in self._entities:
            # Check if relation already exists
            for rel in self._entities[source_id].relations:
                if rel.get("target") == target_id and rel.get("type") == relation_type:
                    return
            self._entities[source_id].relations.append({
                "target": target_id,
                "type": relation_type,
            })
            self._entities[source_id].touch()
        self._publish_knowledge_updated("relation", f"{source_id}->{target_id}")

    def get_relations(self, source_id: str) -> List[Dict[str, str]]:
        return self._ontology.get_relations(source_id)

    def get_related(self, source_id: str, relation_type: Optional[str] = None) -> List[str]:
        return self._ontology.get_related(source_id, relation_type)

    # ---------- Helpers ----------
    def _publish_knowledge_updated(self, knowledge_type: str, entity_id: str) -> None:
        self.publish_event(KnowledgeUpdated(
            repository_name="knowledge",
            entity_id=entity_id,
            payload={"type": knowledge_type},
        ))

    # ---------- Base Repository ----------
    def get(self, entity_id: str) -> Optional[Dict[str, Any]]:
        for store in [self._concepts, self._entities, self._policies, self._frameworks]:
            if entity_id in store:
                return store[entity_id].to_dict()
        return None

    def store(self, obj: Dict[str, Any]) -> str:
        obj_type = obj.get("type")
        if obj_type == "concept":
            return self.store_concept(Concept(**obj))
        elif obj_type == "entity":
            return self.store_entity(KnowledgeEntity(**obj))
        elif obj_type == "policy":
            return self.store_policy(Policy(**obj))
        elif obj_type == "framework":
            return self.store_framework(Framework(**obj))
        else:
            raise ValueError(f"Unknown knowledge type: {obj_type}")

    def update(self, entity_id: str, changes: Dict[str, Any]) -> str:
        # Check all stores
        for store in [self._concepts, self._entities, self._policies, self._frameworks]:
            if entity_id in store:
                obj = store[entity_id]
                for key, value in changes.items():
                    if hasattr(obj, key):
                        setattr(obj, key, value)
                obj.touch()
                self._publish_knowledge_updated(type(obj).__name__.lower(), entity_id)
                return entity_id
        raise EntityNotFoundError(f"Knowledge object '{entity_id}' not found")

    def search(self, query: Dict[str, Any]) -> List[Dict[str, Any]]:
        results = []
        text = query.get("text", "")
        domain = query.get("domain")

        # Search concepts
        for c in self._concepts.values():
            if text.lower() in c.name.lower() or text.lower() in c.description.lower():
                results.append(c.to_dict())
        # Search entities
        for e in self._entities.values():
            if text.lower() in e.name.lower() or text.lower() in e.description.lower():
                results.append(e.to_dict())
        # Search policies by domain
        if domain:
            policies = self.search_policies({"domain": domain, "text": text})
            results.extend([p.to_dict() for p in policies])
        return results

    def delete(self, entity_id: str) -> bool:
        for store in [self._concepts, self._entities, self._policies, self._frameworks]:
            if entity_id in store:
                del store[entity_id]
                return True
        return False
