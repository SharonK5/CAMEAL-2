"""
Email ingestion operation.
"""

from typing import Dict, Any, Optional

from .base import BaseIngestionOperation
from ..ingestion_context import IngestionContext


class EmailIngestionOperation(
    BaseIngestionOperation
):

    operation_name = "ingest_email"

    workflow = "document"


    def execute(
        self,
        mailbox: str,
        folder: str = "INBOX",
        filters: Optional[Dict[str, Any]] = None,
    ):

        request = IngestionContext(

            source_type="email",

            source=mailbox,

            metadata={
                "folder": folder
            },

            parameters={
                "filters": filters or {}
            },
        )


        return self.execute_pipeline(
            request
        )
