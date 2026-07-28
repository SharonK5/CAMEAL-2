# repository/data_memory/raw_repository/repository.py
import uuid
import logging
from typing import Dict, Any, List, Optional
from datetime import datetime

from ...foundation.base import Repository
from ...foundation.models import EntityStatus
from ...foundation.sector import SectorConfig
from ...foundation.exceptions import ValidationError, EntityNotFoundError
from ...foundation.events import RawDocumentCreated
from ...foundation.providers import StorageProvider

from .models import RawDocument, RawDataset, SourceType, FileFormat
from .storage import RawStorage
from .validators import RawValidator

from kernel.events import EventBus
from kernel.lifecycle import HealthStatus

logger = logging.getLogger(__name__)


class RawRepository(Repository):
    """
    Repository for raw data ingestion, storage, and retrieval.
    """

    def __init__(
        self,
        storage_provider: StorageProvider,
        event_bus: Optional[EventBus] = None,
        base_path: str = "raw/",
        sector: Optional[SectorConfig] = None,
    ):
        super().__init__(storage=storage_provider, event_bus=event_bus, sector=sector)

        self._storage = RawStorage(storage_provider, base_path)
        self._event_bus = event_bus
        self._sector = sector

        self._documents: Dict[str, RawDocument] = {}
        self._datasets: Dict[str, RawDataset] = {}
        self._validator = self._load_validator()
        self._metrics = None  # Can be assigned if metrics collection is needed

    def _load_validator(self):
        if self._sector and self._sector.validators:
            class_path = self._sector.validators[0]
            module, class_name = class_path.rsplit(".", 1)
            cls = getattr(__import__(module, fromlist=[class_name]), class_name)
            return cls()
        return RawValidator()

    # ---------- Lifecycle ----------
    def start(self) -> None:
        self._initialized = True
        self._running = True
        logger.info("RawRepository started")

    def stop(self) -> None:
        self._initialized = False
        self._running = False
        logger.info("RawRepository stopped")

    def health(self) -> HealthStatus:
        if not self._initialized:
            return HealthStatus.UNHEALTHY
        try:
            self._storage.list(prefix="")
            return HealthStatus.HEALTHY
        except Exception:
            return HealthStatus.UNHEALTHY

    # ---------- Document Operations ----------
    def ingest_document(
        self,
        data: bytes,
        filename: str,
        source_type: SourceType,
        file_format: FileFormat,
        metadata: Optional[Dict[str, Any]] = None,
        tags: Optional[List[str]] = None,
        provenance: Optional[Dict[str, Any]] = None,
    ) -> str:
        """Ingest a raw document."""
        self._validator.validate_document(data, filename, file_format)

        doc_id = str(uuid.uuid4())
        rel_path = f"documents/{source_type}/{file_format}/{doc_id}_{filename}"
        storage_path = self._storage.store(data, rel_path, metadata)
        content_hash = self._storage.compute_hash(data)

        doc = RawDocument(
            id=doc_id,
            source_type=source_type,
            file_format=file_format,
            filename=filename,
            storage_path=storage_path,
            content_hash=content_hash,
            ingested_at=datetime.now(),
            size_bytes=len(data),
            metadata=metadata or {},
            tags=tags or [],
            provenance=provenance or {},
            status=EntityStatus.ACTIVE,
        )
        self._documents[doc_id] = doc

        self.publish_event(RawDocumentCreated(
            repository_name="raw",
            entity_id=doc_id,
            payload={"filename": filename, "source_type": source_type.value},
        ))

        return doc_id

    def get_document(self, doc_id: str) -> Optional[RawDocument]:
        return self._documents.get(doc_id)

    def get_document_content(self, doc_id: str) -> Optional[bytes]:
        doc = self.get_document(doc_id)
        if not doc:
            return None
        return self._storage.get(doc.storage_path)

    def update_document(self, doc_id: str, changes: Dict[str, Any]) -> str:
        """Update document metadata (not content)."""
        doc = self._documents.get(doc_id)
        if not doc:
            raise EntityNotFoundError(f"Document '{doc_id}' not found")
        for key, value in changes.items():
            if hasattr(doc, key):
                setattr(doc, key, value)
        doc.touch()
        return doc_id

    def delete_document(self, doc_id: str) -> bool:
        doc = self._documents.pop(doc_id, None)
        if not doc:
            return False
        self._storage.delete(doc.storage_path)
        return True

    def search_documents(self, query: Dict[str, Any]) -> List[RawDocument]:
        results = []
        for doc in self._documents.values():
            if self._matches_query(doc, query):
                results.append(doc)
        return results

    def _matches_query(self, obj: Any, query: Dict[str, Any]) -> bool:
        for key, value in query.items():
            if key == "tags":
                if not all(t in obj.tags for t in value):
                    return False
            elif key == "source_type":
                if obj.source_type != value:
                    return False
            elif key == "file_format":
                if obj.file_format != value:
                    return False
            elif key in obj.metadata:
                if obj.metadata[key] != value:
                    return False
            else:
                return False
        return True

    # ---------- Dataset Operations ----------
    # For brevity, similar methods (ingest_dataset, get_dataset, etc.)
    # are omitted in this example but would follow the same pattern.

    # ---------- Base Repository ----------
    def get(self, entity_id: str) -> Optional[Dict[str, Any]]:
        doc = self.get_document(entity_id)
        if doc:
            return doc.to_dict()
        # Check datasets as well (if implemented)
        return None

    def store(self, obj: Dict[str, Any]) -> str:
        obj_type = obj.get("type")
        if obj_type == "document":
            return self.ingest_document(
                data=obj["data"],
                filename=obj["filename"],
                source_type=obj["source_type"],
                file_format=obj["file_format"],
                metadata=obj.get("metadata"),
                tags=obj.get("tags"),
                provenance=obj.get("provenance"),
            )
        else:
            raise ValueError(f"Unknown object type: {obj_type}")

    def update(self, entity_id: str, changes: Dict[str, Any]) -> str:
        return self.update_document(entity_id, changes)

    def search(self, query: Dict[str, Any]) -> List[Dict[str, Any]]:
        results = []
        doc_query = {k: v for k, v in query.items() if k in ["source_type", "file_format", "tags"]}
        if doc_query:
            results.extend([d.to_dict() for d in self.search_documents(doc_query)])
        return results

    def delete(self, entity_id: str) -> bool:
        if entity_id in self._documents:
            return self.delete_document(entity_id)
        # Check datasets if implemented
        return False
