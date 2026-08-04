# ingestion/stages/evidence_mapping.py
from ingestion.stages.base_stage import BaseStage
from ingestion.contracts import ExecutionContext
from ingestion.models import Evidence
import uuid

class EvidenceMappingStage(BaseStage):
    def get_name(self) -> str:
        return "evidence_mapping"

    def execute(self, context: ExecutionContext) -> ExecutionContext:
        # Convert document to evidence if needed
        doc = context.document
        if doc and doc.content:
            evidence = Evidence(
                id=str(uuid.uuid4()),
                artifact_id=context.artifact.id if context.artifact else "unknown",
                source=doc.profile.file_name,
                content=doc.content[:500],  # snippet
                confidence=1.0
            )
            context.stage_outputs["evidence"] = evidence
        return context
