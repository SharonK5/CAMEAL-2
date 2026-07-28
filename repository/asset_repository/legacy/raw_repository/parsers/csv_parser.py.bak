# repository/data_memory/raw_repository/parsers/csv_parser.py
"""
Basic CSV parser – extracts headers and rows.
"""

import csv
import io
from typing import Dict, Any


class CSVParser:
    @staticmethod
    def parse(data: bytes) -> Dict[str, Any]:
        """
        Parse CSV data and extract headers and rows.

        Returns:
            Dict with headers and rows.
        """
        text = data.decode("utf-8", errors="ignore")
        reader = csv.reader(io.StringIO(text))
        rows = list(reader)
        if rows:
            headers = rows[0]
            data_rows = rows[1:]
        else:
            headers = []
            data_rows = []
        return {
            "headers": headers,
            "rows": data_rows,
            "row_count": len(data_rows),
        }
