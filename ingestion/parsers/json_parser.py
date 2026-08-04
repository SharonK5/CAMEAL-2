"""
JSON ingestion parser.
"""

import json

from .base import BaseParser


class JSONParser(BaseParser):

    supported_extensions = [
        ".json",
    ]

    supported_mime_types = [
        "application/json",
    ]


    def parse(
        self,
        content: bytes | str,
        metadata=None,
    ):

        if isinstance(content, bytes):
            content = content.decode(
                "utf-8",
                errors="ignore",
            )

        data = json.loads(
            content
        )

        return {
            "type": "document",
            "format": "json",
            "content": data,
            "metadata": metadata or {},
        }
