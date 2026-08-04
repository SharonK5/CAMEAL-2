"""
Markdown parser.
"""

from pathlib import Path

import markdown

from .base import BaseParser


class MarkdownParser(BaseParser):

    supported_extensions = [
        ".md",
        ".markdown",
    ]

    def parse(
        self,
        file_path: Path,
    ) -> dict:

        markdown_text = file_path.read_text(
            encoding="utf-8"
        )

        html = markdown.markdown(
            markdown_text
        )

        return {
            "type": "document",
            "format": "markdown",
            "content": markdown_text,
            "metadata": {
                "generated_html": html,
                "source": str(file_path),
            },
            "content_type": "text/markdown",
            "extraction_method": "markdown_parser",
        }
