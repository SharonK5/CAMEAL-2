"""
Web ingestion operation.
"""

from typing import Dict, Any, Optional

from .base import BaseIngestionOperation
from ..ingestion_context import IngestionContext


class WebIngestionOperation(
    BaseIngestionOperation
):

    operation_name = "ingest_web"

    workflow = "document"


    def execute(
        self,
        url: str,
        metadata: Optional[Dict[str, Any]] = None,
    ):

        request = IngestionContext(

            source_type="web",

            source=url,

            metadata=metadata or {},

            parameters={
                "url": url,
            },
        )


        return self.execute_pipeline(
            request
        )
