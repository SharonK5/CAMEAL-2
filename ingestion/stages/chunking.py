# ingestion/stages/chunking.py
from ingestion.stages.base_stage import BaseStage
from ingestion.contracts import ExecutionContext
from ingestion.models import Chunk
import uuid

class ChunkingStage(BaseStage):
    def get_name(self) -> str:
        return "chunking"

    def execute(self, context: ExecutionContext) -> ExecutionContext:
        policy = context.get_service(
            "policy"
        ).get_policy_data(
        "chunking"
        )
        strategy = policy.get("default_strategy", "fixed")
        max_size = policy.get("max_chunk_size", 1024)

        doc = context.document
        if not doc or not doc.content:
            return context

        text = doc.content
        chunks = []
        # Simple fixed-size chunking (word-based)
        words = text.split()
        chunk_id = 0
        for i in range(0, len(words), max_size):
            chunk_text = " ".join(words[i:i+max_size])
            chunk = Chunk(
                id=str(uuid.uuid4()),
                document_id=doc.id or "unknown",
                content=chunk_text,
                start_index=i,
                end_index=min(i+max_size, len(words))
            )
            chunks.append(chunk)
        context.stage_outputs["chunks"] = chunks
        return context
