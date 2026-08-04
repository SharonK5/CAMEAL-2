# ingestion/stages/format_detection.py
from ingestion.stages.base_stage import BaseStage
from ingestion.contracts import ExecutionContext

class FormatDetectionStage(BaseStage):
    def get_name(self) -> str:
        return "format_detection"

    def execute(self, context: ExecutionContext) -> ExecutionContext:
        # Already have MIME type from acquisition
        return context
