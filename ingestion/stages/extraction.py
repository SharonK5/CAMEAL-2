# ingestion/stages/extraction.py
from ingestion.stages.base_stage import BaseStage
from ingestion.contracts import ExecutionContext

class ExtractionStage(BaseStage):
    """Extract content from non-textual formats (e.g., images, binary)."""
    def get_name(self) -> str:
        return "extraction"

    def execute(self, context: ExecutionContext) -> ExecutionContext:
        # For now, just pass raw bytes as content if no text yet
        if context.document and context.document.content is None:
            # Assume raw_bytes can be decoded
            try:
                context.document.content = context.document.raw_bytes.decode("utf-8")
            except UnicodeDecodeError:
                # Could trigger OCR later
                pass
        return context
