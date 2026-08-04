# ingestion/contracts/parser_contract.py
from abc import ABC, abstractmethod
from typing import Optional
from ingestion.models.document import Document

class Parser(ABC):
    @abstractmethod
    def parse(self, document: Document) -> Document:
        """Parse raw content and populate document.content and metadata."""
        pass

    @abstractmethod
    def supports_mime_type(self, mime_type: str) -> bool:
        pass
