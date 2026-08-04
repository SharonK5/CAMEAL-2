"""
Archive parser.

Handles compressed document packages.
"""

from pathlib import Path
from typing import Dict
import zipfile
import tarfile

from .base import BaseParser


class ArchiveParser(BaseParser):

    name = "archive"

    supported_extensions = [
        ".zip",
        ".tar",
        ".gz",
        ".tgz",
        ".tar.gz",
    ]

    supported_mime_types = [
        "application/zip",
        "application/gzip",
        "application/x-tar",
    ]


    def parse(
        self,
        source: str,
    ) -> Dict:

        path = Path(source)

        if not path.exists():
            raise FileNotFoundError(
                source
            )

        contents = []

        if zipfile.is_zipfile(path):

            with zipfile.ZipFile(path) as archive:
                contents = archive.namelist()

        elif tarfile.is_tarfile(path):

            with tarfile.open(path) as archive:
                contents = archive.getnames()

        else:
            raise ValueError(
                f"Unsupported archive format: {path}"
            )


        return {
            "type": "archive",
            "file_name": path.name,
            "extension": path.suffix,
            "contents": contents,
            "file_count": len(contents),
            "processing_required": [
                "archive_extraction",
                "recursive_ingestion",
            ],
            "source": str(path),
        }
