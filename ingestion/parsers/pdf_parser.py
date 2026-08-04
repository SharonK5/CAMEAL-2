"""
PDF document parser.
"""

from pathlib import Path
import fitz

from .base import BaseParser


class PDFParser(BaseParser):

    supported_extensions = [
        ".pdf"
    ]


    def parse(
        self,
        file_path: Path
    ) -> dict:

        document = fitz.open(
            file_path
        )

        pages = []

        for number, page in enumerate(document):

            text = page.get_text()

            pages.append(
                {
                    "page": number + 1,
                    "text": text.strip()
                }
            )


        return {

            "type": "pdf",

            "source": str(file_path),

            "pages": pages,

            "page_count": len(pages),

            "metadata": document.metadata
        }
