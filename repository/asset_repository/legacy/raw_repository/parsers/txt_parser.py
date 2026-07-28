# repository/data_memory/raw_repository/parsers/txt_parser.py
"""
Basic TXT parser – returns the text content.
"""

from typing import Dict, Any


class TXTParser:
    @staticmethod
    def parse(data: bytes) -> Dict[str, Any]:
        """
        Parse plain text data.
        """
        text = data.decode("utf-8", errors="ignore")
        return {
            "text": text,
            "length": len(text),
            "line_count": text.count("\n") + 1,
        }
