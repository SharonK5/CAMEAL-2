# ingestion/stages/embedding.py
from ingestion.stages.base_stage import BaseStage
from ingestion.contracts import ExecutionContext

class EmbeddingStage(BaseStage):
    def get_name(self) -> str:
        return "embedding"

    def execute(self, context: ExecutionContext) -> ExecutionContext:
        # Stub: generate embeddings for chunks
        chunks = context.stage_outputs.get("chunks", [])
        for chunk in chunks:
            # Call embedding model
            chunk.embedding = [0.1] * 384  # dummy
        return context
