# ingestion/stages/parsing.py

from ingestion.stages.base_stage import BaseStage
from ingestion.context.execution_context import ExecutionContext


class ParsingStage(BaseStage):
    """
    Parse document using the appropriate parser.
    """

    name = "parsing"

    def execute(
        self,
        context: ExecutionContext,
    ) -> ExecutionContext:
        """
        Parse the document.
        """
        parser_registry = context.get_service("parser")

        if parser_registry is None:
            raise RuntimeError(
                "Parser registry not available in execution context"
            )

        document = context.document

        if document is None:
            raise RuntimeError(
                "No document available for parsing"
            )

        # Resolve parser by MIME type
        parser_class = parser_registry.resolve(
            document.profile.mime_type
        )
        
        # Instantiate the parser
        parser = parser_class()

        # Parse the document
        context.document = parser.parse(document)

        # Record metrics
        if context.document and context.document.content:
            context.record_stage_metric(
                self.name,
                "content_length",
                len(context.document.content)
            )

        # Store stage output
        context.add_stage_output(
            self.name,
            {
                "parser": parser.__class__.__name__,
                "mime_type": document.profile.mime_type,
                "status": "completed",
            }
        )

        return context
