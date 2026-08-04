# ingestion/operations/ingest_dataset.py

"""
Dataset ingestion operation.

Supports ingestion of datasets through the standard
ingestion runtime pipeline.
"""

from typing import Any, Dict, Optional

from ingestion.models import IngestionRequest


class DatasetIngestionOperation:
    """
    Dataset ingestion entry point.

    Delegates execution to the ingestion runtime.
    """

    operation_name = "ingest_dataset"


    def __init__(
        self,
        ingestion_engine,
    ):
        self.engine = ingestion_engine


    def execute(
        self,
        dataset_uri: str,
        dataset_type: str = "dataset",
        metadata: Optional[Dict[str, Any]] = None,
        options: Optional[Dict[str, Any]] = None,
    ):

        request = IngestionRequest(
            source_uri=dataset_uri,
            source_type=dataset_type,
            ingestion_type="batch",
            metadata=metadata or {},
            options=options or {},
        )


        return self.engine.ingest(
            request
        )
