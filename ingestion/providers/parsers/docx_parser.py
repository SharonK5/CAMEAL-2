# ingestion/providers/parsers/docx_parser.py
from ingestion.contracts import Parser
from ingestion.models import Document

class DocxParser(Parser):
    def parse(self, document: Document) -> Document:
        # Use python-docx
        document.content = "Extracted DOCX content (dummy)"
        document.metadata["parser"] = "DocxParser"
        return document

    def supports_mime_type(self, mime_type: str) -> bool:
        return mime_type == "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
