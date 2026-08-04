"""
HTML document parser.
"""

from pathlib import Path

from bs4 import BeautifulSoup

from .base import BaseParser


class HTMLParser(BaseParser):

    supported_extensions = [
        ".html",
        ".htm",
    ]

    def parse(
        self,
        file_path: Path,
    ) -> dict:

        html = file_path.read_text(
            encoding="utf-8",
            errors="ignore",
        )

        soup = BeautifulSoup(
            html,
            "html.parser",
        )

        for tag in soup(
            [
                "script",
                "style",
                "nav",
                "footer",
            ]
        ):
            tag.extract()

        content = soup.get_text(
            separator="\n"
        )

        return {
            "type": "document",
            "format": "html",
            "content": content,
            "metadata": {
                "title": (
                    soup.title.text
                    if soup.title
                    else None
                ),
                "source": str(file_path),
            },
            "content_type": "text/html",
            "extraction_method": "html_parser",
        }
