"""
Entity extraction stage.

Extracts candidate entities from normalized content.
"""

from datetime import datetime, timezone

from .base_stage import BaseStage



class EntityExtractionStage(BaseStage):

    name = "entity_extraction"



    def __init__(
        self,
        extractor=None
    ):

        self.extractor = extractor



    def execute(
        self,
        context
    ):

        entities = []


        for document in context.documents:

            extracted = self.extract(
                document.content
            )

            entities.extend(
                extracted
            )


        context.entities = entities


        context.add_event(
            stage=self.name,
            action="entities_extracted",
            count=len(entities),
            timestamp=datetime.now(timezone.utc)
        )


        return context



    def extract(
        self,
        text
    ):

        if self.extractor:

            return self.extractor.extract(
                text
            )


        return []
