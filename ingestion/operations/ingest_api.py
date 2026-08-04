# ingestion/operations/ingest_api.py

"""
API ingestion operation.

Creates an ingestion request and delegates
execution to the workflow runtime.
"""

from typing import Dict, Any, Optional

from .base import BaseIngestionOperation
from ingestion.models import IngestionRequest


class APIIngestionOperation(
    BaseIngestionOperation
):

    operation_name = "ingest_api"

    workflow = "document"


    def execute(
        self,
        endpoint: str,
        method: str = "GET",
        headers: Optional[Dict[str, str]] = None,
        payload: Optional[Any] = None,
        metadata: Optional[Dict[str, Any]] = None,
    ):

        request = IngestionRequest(

            source_uri=endpoint,

            source_type="api",

            ingestion_type=self.workflow,

            metadata=metadata or {},

            options={
                "method": method,
                "headers": headers or {},
                "payload": payload,
            },
        )


        return self.execute_pipeline(
            request
        )
