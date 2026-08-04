# ingestion/services/document_service.py
from ingestion.models import Document
from typing import Optional

class DocumentService:
    def get_document(self, doc_id: str) -> Optional[Document]:
        # retrieve from storage
        pass

    def save_document(self, doc: Document) -> str:
        # store
        return doc.id or "new_id"
