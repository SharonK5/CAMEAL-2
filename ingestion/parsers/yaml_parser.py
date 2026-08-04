"""
YAML ingestion parser.
"""

import yaml

from .base import BaseParser


class YAMLParser(BaseParser):

    supported_extensions = [
        ".yaml",
        ".yml",
    ]

    supported_mime_types = [
        "application/x-yaml",
        "application/yaml",
        "text/yaml",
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

        data = yaml.safe_load(
            content
        )

        return {
            "type": "configuration",
            "format": "yaml",
            "content": data,
            "metadata": metadata or {},
        }
