"""
XML ingestion parser.
"""

import xml.etree.ElementTree as ET

from .base import BaseParser


class XMLParser(BaseParser):

    supported_extensions = [
        ".xml",
    ]

    supported_mime_types = [
        "application/xml",
        "text/xml",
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

        root = ET.fromstring(
            content
        )

        return {
            "type": "document",
            "format": "xml",
            "root": root.tag,
            "content": self._element_to_dict(root),
            "metadata": metadata or {},
        }


    def _element_to_dict(
        self,
        element,
    ):

        result = {}

        for child in element:
            result[child.tag] = (
                self._element_to_dict(child)
                if len(child)
                else child.text
            )

        return result
