# ingestion/parsers/text_parser.py

from __future__ import annotations

from pathlib import Path

from ingestion.parsers.base import BaseParser
from ingestion.models.document import Document


class TextParser(BaseParser):
    """
    Parser for plain text documents.

    Converts raw text into the canonical Document model.
    """


    def supports(
        self,
        file_path: Path,
    ) -> bool:
        """
        Check whether parser supports this file.
        """

        return file_path.suffix.lower() in {
            ".txt",
            ".text",
            ".log",
        }


    def parse(
        self,
        document: Document,
    ) -> Document:
        """
        Parse text content into Document.

        The document already contains raw bytes
        from acquisition.
        """


        if document.raw_bytes is None:
            raise ValueError(
                "No raw bytes available for text parsing"
            )


        content = document.raw_bytes.decode(
            "utf-8",
            errors="replace",
        )


        document.content = content


        document.metadata.update(
            {
                "format": "text",
                "encoding": "utf-8",
                "characters": len(content),
            }
        )


        return document
