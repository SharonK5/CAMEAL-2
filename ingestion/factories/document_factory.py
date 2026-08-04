#ingestion/factories/document_factory.py
from pathlib import Path
from ingestion.factories.document_factory import DocumentFactory


class ParsingStage(BaseStage):

    name = "parsing"

    def __init__(
        self,
        parser_registry,
        document_factory=None,
    ):

        self.parser_registry = parser_registry

        self.document_factory = (
            document_factory
            or DocumentFactory()
        )


    def execute(self, context):

        file_path = Path(
            context.source
        )


        parser = self.parser_registry.get(
            file_path.suffix.lower()
        )


        parsed = parser.parse(
            file_path
        )


        document = self.document_factory.create(
            parsed
        )


        context.documents = [
            document
        ]


        return context
