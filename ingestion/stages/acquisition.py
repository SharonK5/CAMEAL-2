# ingestion/stages/acquisition.py

from pathlib import Path
from datetime import datetime, timezone
import hashlib
import os

from ingestion.stages.base_stage import BaseStage
from ingestion.context.execution_context import ExecutionContext
from ingestion.models import Document, DocumentProfile


class AcquisitionStage(BaseStage):
    """
    Acquires content from the source URI (file, S3, etc.).
    """

    name = "acquisition"

    def execute(
        self,
        context: ExecutionContext,
    ) -> ExecutionContext:
        """
        Acquire the document from the source.
        """
        uri = context.request.source_uri
        source_type = context.request.source_type

        # Handle file:// URIs
        if uri.startswith("file://"):
            path_str = uri[7:]
            path = Path(path_str)
            
            # Read the file
            with open(path, "rb") as f:
                raw = f.read()
            
            # Get file stats
            stat = path.stat()
            
            # Create profile
            profile = DocumentProfile(
                file_name=path.name,
                file_size=stat.st_size,
                mime_type=self._guess_mime(path),
                hash=hashlib.sha256(raw).hexdigest(),
                created_at=datetime.fromtimestamp(stat.st_ctime, tz=timezone.utc),
                modified_at=datetime.fromtimestamp(stat.st_mtime, tz=timezone.utc),
            )
            
            # Create document with source_uri
            doc = Document(
                source_uri=uri,  # REQUIRED
                profile=profile,
                raw_bytes=raw,
                metadata={
                    "acquired_at": datetime.now(timezone.utc).isoformat(),
                    "source_type": source_type,
                },
            )
            
            context.document = doc
            
            # Record metrics
            context.record_stage_metric(
                self.name,
                "file_size_bytes",
                stat.st_size,
            )
            context.record_stage_metric(
                self.name,
                "mime_type",
                profile.mime_type,
            )
            
            context.add_stage_output(
                self.name,
                {
                    "source_uri": uri,
                    "file_name": path.name,
                    "file_size": stat.st_size,
                    "mime_type": profile.mime_type,
                },
            )
            
            return context

        elif uri.startswith("http"):
            # Use requests in real code
            import requests
            response = requests.get(uri)
            response.raise_for_status()
            raw = response.content
            
            profile = DocumentProfile(
                file_name=uri.split("/")[-1] or "unknown",
                file_size=len(raw),
                mime_type=response.headers.get("content-type", "application/octet-stream"),
                hash=hashlib.sha256(raw).hexdigest(),
            )
            
            doc = Document(
                source_uri=uri,  # REQUIRED
                profile=profile,
                raw_bytes=raw,
                metadata={
                    "acquired_at": datetime.now(timezone.utc).isoformat(),
                    "source_type": source_type,
                },
            )
            
            context.document = doc
            return context

        else:
            raise ValueError(f"Unsupported source URI: {uri}")

    def _guess_mime(self, path: Path) -> str:
        """Guess MIME type from file extension."""
        ext = path.suffix.lower()
        mime_map = {
            ".pdf": "application/pdf",
            ".txt": "text/plain",
            ".text": "text/plain",
            ".log": "text/plain",
            ".docx": "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
            ".xlsx": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            ".pptx": "application/vnd.openxmlformats-officedocument.presentationml.presentation",
            ".csv": "text/csv",
            ".json": "application/json",
            ".xml": "application/xml",
            ".html": "text/html",
            ".md": "text/markdown",
        }
        return mime_map.get(ext, "application/octet-stream")
