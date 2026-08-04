# ingestion/operations/ingest_directory.py

from __future__ import annotations

from typing import Any, Dict, Optional

from ingestion.models import IngestionRequest


class DirectoryIngestionOperation:
    """
    Directory ingestion entry point.

    Creates an ingestion request and delegates execution
    to the ingestion runtime.
    """

    operation_name = "ingest_directory"


    def __init__(
        self,
        ingestion_engine,
    ):
        self.engine = ingestion_engine


    def execute(
        self,
        directory_path: str,
        options: Optional[Dict[str, Any]] = None,
        metadata: Optional[Dict[str, Any]] = None,
    ):

        request = IngestionRequest(
            source_uri=f"file://{directory_path}",
            source_type="directory",
            ingestion_type="batch",
            options=options or {},
            metadata=metadata or {},
        )


        return self.engine.ingest(
            request
        )
