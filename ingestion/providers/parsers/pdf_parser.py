# ingestion/providers/parsers/pdf_parser.py
from ingestion.contracts import Parser
from ingestion.models import Document

class PDFParser(Parser):
    def parse(self, document: Document) -> Document:
        # Use PyPDF2 or pdfplumber
        # For now, dummy
        document.content = "Extracted PDF content (dummy)"
        document.metadata["parser"] = "PDFParser"
        return document

    def supports_mime_type(self, mime_type: str) -> bool:
        return mime_type == "application/pdf"
