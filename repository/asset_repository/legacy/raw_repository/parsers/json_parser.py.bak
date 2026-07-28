# repository/data_memory/raw_repository/parsers/json_parser.py
"""
Basic JSON parser – loads JSON data.
"""

import json
from typing import Dict, Any


class JSONParser:
    @staticmethod
    def parse(data: bytes) -> Dict[str, Any]:
        """
        Parse JSON data and return the parsed structure.
        """
        text = data.decode("utf-8", errors="ignore")
        parsed = json.loads(text)
        return {
            "data": parsed,
            "type": type(parsed).__name__,
        }
