"""
Message queue ingestion operation.
"""

from typing import Dict, Any, Optional

from .base import BaseIngestionOperation
from ..ingestion_context import IngestionContext


class MessageQueueIngestionOperation(
    BaseIngestionOperation
):

    operation_name = "ingest_message_queue"

    workflow = "batch"


    def execute(
        self,
        broker: str,
        topic: str,
        consumer_group: Optional[str] = None,
        metadata: Optional[Dict[str, Any]] = None,
    ):

        request = IngestionContext(

            source_type="message_queue",

            source=broker,

            metadata=metadata or {},

            parameters={
                "topic": topic,
                "consumer_group": consumer_group,
            },
        )


        return self.execute_pipeline(
            request
        )
