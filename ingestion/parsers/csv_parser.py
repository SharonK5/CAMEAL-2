import csv
import io

from .base import BaseParser


class CSVParser(BaseParser):

    supported_extensions = [
        ".csv",
    ]

    supported_mime_types = [
        "text/csv",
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

        reader = csv.DictReader(
            io.StringIO(content)
        )

        records = list(reader)

        return {
            "type": "dataset",
            "format": "csv",
            "records": records,
            "count": len(records),
            "metadata": metadata or {},
        }
