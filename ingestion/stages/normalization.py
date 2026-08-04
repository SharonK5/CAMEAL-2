# ingestion/stages/normalization.py
from ingestion.stages.base_stage import BaseStage
from ingestion.contracts import ExecutionContext

class NormalizationStage(BaseStage):
    def get_name(self) -> str:
        return "normalization"

    def execute(self, context: ExecutionContext) -> ExecutionContext:
        # Normalize Unicode, etc.
        if context.document and context.document.content:
            import unicodedata
            context.document.content = unicodedata.normalize("NFKC", context.document.content)
        return context
