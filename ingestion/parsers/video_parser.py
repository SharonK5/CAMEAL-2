"""
Video parser.

Extracts structural information from video files.
"""

from pathlib import Path
from typing import Dict

from .base import BaseParser


class VideoParser(BaseParser):

    name = "video"

    supported_extensions = [
        ".mp4",
        ".avi",
        ".mov",
        ".mkv",
        ".webm",
    ]


    def supports(
        self,
        file_path: Path,
    ) -> bool:

        return (
            file_path.suffix.lower()
            in self.supported_extensions
        )


    def parse(
        self,
        file_path: Path,
    ) -> Dict:

        if not file_path.exists():
            raise FileNotFoundError(
                str(file_path)
            )


        return {
            "type": "video",

            "format": file_path.suffix.lower(),

            "file_name": file_path.name,

            "extension": file_path.suffix.lower(),

            "size_bytes": file_path.stat().st_size,

            "streams": {
                "video": True,
                "audio": True,
            },

            "processing_required": [
                "frame_extraction",
                "audio_extraction",
                "transcription",
            ],

            "source": str(file_path),

            "extraction_method": "video_parser",
        }
