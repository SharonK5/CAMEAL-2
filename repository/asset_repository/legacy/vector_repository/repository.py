# repository/intelligence_memory/vector_repository/repository.py
import uuid
import logging
from typing import Dict, Any, List, Optional

from ...foundation.base import Repository
from ...foundation.exceptions import EntityNotFoundError, DuplicateEntityError
from ...foundation.events import RepositoryEvent

from .models import SemanticIndex, Embedding, RetrievalMetadata
from .validators import VectorValidator

from kernel.events import EventBus
from kernel.lifecycle import HealthStatus

logger = logging.getLogger(__name__)


class VectorRepository(Repository):
    """Repository for embeddings, semantic indexes, and retrieval metadata."""

    def __init__(self, event_bus: Optional[EventBus] = None, sector=None):
        super().__init__(event_bus=event_bus, sector=sector)
        self._indices: Dict[str, SemanticIndex] = {}
        self._embeddings: Dict[str, Embedding] = {}
        self._retrieval_metadata: Dict[str, RetrievalMetadata] = {}
        self._validator = VectorValidator()

    def start(self) -> None:
        self._initialized = True
        self._running = True
        logger.info("VectorRepository started")

    def stop(self) -> None:
        self._initialized = False
        self._running = False
        logger.info("VectorRepository stopped")

    def health(self) -> HealthStatus:
        return HealthStatus.HEALTHY if self._initialized else HealthStatus.UNHEALTHY

    # ---------- Indices ----------
    def store_index(self, index: SemanticIndex) -> str:
        self._validator.validate_index(index)
        if not index.id:
            index.id = str(uuid.uuid4())
        if index.id in self._indices:
            raise DuplicateEntityError(f"Index '{index.id}' already exists")
        self._indices[index.id] = index
        return index.id

    def get_index(self, index_id: str) -> Optional[SemanticIndex]:
        return self._indices.get(index_id)

    def update_index(self, index_id: str, changes: Dict[str, Any]) -> str:
        index = self._indices.get(index_id)
        if not index:
            raise EntityNotFoundError(f"Index '{index_id}' not found")
        for key, value in changes.items():
            if hasattr(index, key):
                setattr(index, key, value)
        index.touch()
        return index_id

    def delete_index(self, index_id: str) -> bool:
        if index_id in self._indices:
            del self._indices[index_id]
            # Also delete all embeddings associated with this index
            ids_to_remove = [eid for eid, e in self._embeddings.items() if e.index_id == index_id]
            for eid in ids_to_remove:
                del self._embeddings[eid]
            return True
        return False

    # ---------- Embeddings ----------
    def store_embedding(self, embedding: Embedding) -> str:
        self._validator.validate_embedding(embedding)
        # Ensure the index exists
        if embedding.index_id not in self._indices:
            raise EntityNotFoundError(f"Index '{embedding.index_id}' not found")
        if not embedding.id:
            embedding.id = str(uuid.uuid4())
        if embedding.id in self._embeddings:
            raise DuplicateEntityError(f"Embedding '{embedding.id}' already exists")
        self._embeddings[embedding.id] = embedding
        # Update index count
        index = self._indices[embedding.index_id]
        index.total_vectors += 1
        index.touch()
        return embedding.id

    def get_embedding(self, embedding_id: str) -> Optional[Embedding]:
        return self._embeddings.get(embedding_id)

    def get_embeddings_by_index(self, index_id: str) -> List[Embedding]:
        return [e for e in self._embeddings.values() if e.index_id == index_id]

    def delete_embedding(self, embedding_id: str) -> bool:
        embedding = self._embeddings.pop(embedding_id, None)
        if embedding:
            # Decrement index count
            index = self._indices.get(embedding.index_id)
            if index:
                index.total_vectors = max(0, index.total_vectors - 1)
                index.touch()
            return True
        return False

    # ---------- Retrieval Metadata ----------
    def store_retrieval_metadata(self, retrieval: RetrievalMetadata) -> str:
        if not retrieval.id:
            retrieval.id = str(uuid.uuid4())
        self._retrieval_metadata[retrieval.id] = retrieval
        return retrieval.id

    def get_retrieval_metadata(self, retrieval_id: str) -> Optional[RetrievalMetadata]:
        return self._retrieval_metadata.get(retrieval_id)

    def search_retrieval_history(self, query: str) -> List[RetrievalMetadata]:
        """Search retrieval history by query text."""
        return [r for r in self._retrieval_metadata.values() if query.lower() in r.query.lower()]

    # ---------- Base Repository ----------
    def get(self, entity_id: str) -> Optional[Dict[str, Any]]:
        if entity_id in self._indices:
            return self._indices[entity_id].to_dict()
        if entity_id in self._embeddings:
            return self._embeddings[entity_id].to_dict()
        if entity_id in self._retrieval_metadata:
            return self._retrieval_metadata[entity_id].to_dict()
        return None

    def store(self, obj: Dict[str, Any]) -> str:
        obj_type = obj.get("type")
        if obj_type == "index":
            return self.store_index(SemanticIndex(**obj))
        elif obj_type == "embedding":
            return self.store_embedding(Embedding(**obj))
        elif obj_type == "retrieval":
            return self.store_retrieval_metadata(RetrievalMetadata(**obj))
        else:
            raise ValueError(f"Unknown vector type: {obj_type}")

    def update(self, entity_id: str, changes: Dict[str, Any]) -> str:
        if entity_id in self._indices:
            return self.update_index(entity_id, changes)
        elif entity_id in self._embeddings:
            emb = self._embeddings[entity_id]
            for key, value in changes.items():
                if hasattr(emb, key):
                    setattr(emb, key, value)
            emb.touch()
            return entity_id
        else:
            raise EntityNotFoundError(f"Entity '{entity_id}' not found")

    def search(self, query: Dict[str, Any]) -> List[Dict[str, Any]]:
        # For embeddings, we don't have semantic search in the repo; that's for the provider.
        # Instead, we can search by domain or index name.
        domain = query.get("domain")
        results = []
        for idx in self._indices.values():
            if domain and idx.domain != domain:
                continue
            results.append(idx.to_dict())
        return results

    def delete(self, entity_id: str) -> bool:
        if entity_id in self._indices:
            return self.delete_index(entity_id)
        if entity_id in self._embeddings:
            return self.delete_embedding(entity_id)
        if entity_id in self._retrieval_metadata:
            del self._retrieval_metadata[entity_id]
            return True
        return False
