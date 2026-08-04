"""
Database ingestion operation.

Supports:
- relational databases
- analytical databases
- data warehouses
"""

from typing import Any, Dict, Optional

from .base import BaseIngestionOperation
from ingestion.models import IngestionRequest


class DatabaseIngestionOperation(BaseIngestionOperation):
    """
    Database ingestion entry point.

    Delegates execution to the workflow runtime.
    """

    operation_name = "ingest_database"

    workflow = "batch"

    def execute(
        self,
        connection_config: Dict[str, Any],
        query: str,
        metadata: Optional[Dict[str, Any]] = None,
    ):

        request = IngestionRequest(
            source_uri="database://source",
            source_type="database",
            ingestion_type="batch",
            metadata=metadata or {},
            options={
                "connection": connection_config,
                "query": query,
            },
        )

        return self.execute_pipeline(
            request
        )
