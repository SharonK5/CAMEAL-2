# ingestion/stages/metadata_extraction.py
from ingestion.stages.base_stage import BaseStage
from ingestion.contracts import ExecutionContext

class MetadataExtractionStage(BaseStage):
    def get_name(self) -> str:
        return "metadata_extraction"

    def execute(self, context: ExecutionContext) -> ExecutionContext:
        # Could extract title, author, dates from content
        return context
