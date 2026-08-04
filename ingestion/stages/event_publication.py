"""
Event Publication Stage.

Publishes ingestion lifecycle events.

Examples:
- EvidenceCreated
- EvidenceIndexed
- EvidenceStored
- IngestionCompleted

Does NOT:
- contain event consumers
- contain business logic
"""

from datetime import datetime, timezone

from .base_stage import BaseStage



class EventPublicationStage(BaseStage):

    name = "event_publication"



    def __init__(
        self,
        event_bus,
    ):

        self.event_bus = event_bus



    def execute(
        self,
        context,
    ):


        event = {

            "event_type":
                "INGESTION_COMPLETED",

            "ingestion_id":
                context.ingestion_id,

            "evidence_count":
                len(
                    context.evidence_objects
                ),

            "timestamp":
                datetime.now(
                    timezone.utc
                ).isoformat(),

            "provenance":
                context.metadata.get(
                    "provenance"
                )

        }


        self.event_bus.publish(
            event
        )


        context.metadata[
            "event_published"
        ] = True


        return context
