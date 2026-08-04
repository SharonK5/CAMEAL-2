# ingestion/stages/cleaning.py
from ingestion.stages.base_stage import BaseStage
from ingestion.contracts import ExecutionContext
import re

class CleaningStage(BaseStage):
    def get_name(self) -> str:
        return "cleaning"

    def execute(self, context: ExecutionContext) -> ExecutionContext:
        if context.document and context.document.content:
            # Remove extra whitespace, control characters
            content = context.document.content
            content = re.sub(r'\s+', ' ', content).strip()
            context.document.content = content
        return context
