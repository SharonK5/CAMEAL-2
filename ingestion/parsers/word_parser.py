"""
Microsoft Word parser.
"""

from pathlib import Path

from docx import Document

from .base import BaseParser



class WordParser(BaseParser):

    supported_extensions = [
        ".docx"
    ]


    def parse(
        self,
        file_path: Path
    ) -> dict:


        document = Document(
            file_path
        )


        paragraphs = []

        for paragraph in document.paragraphs:

            text = paragraph.text.strip()

            if text:

                paragraphs.append(
                    text
                )


        tables = []


        for table in document.tables:

            rows = []

            for row in table.rows:

                rows.append(
                    [
                        cell.text.strip()
                        for cell in row.cells
                    ]
                )

            tables.append(rows)



        return {

            "type": "word",

            "source": str(file_path),

            "paragraphs": paragraphs,

            "tables": tables

        }
