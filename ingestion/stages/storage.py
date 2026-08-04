# ingestion/stages/storage.py

from ingestion.stages.base_stage import BaseStage
from ingestion.context.execution_context import ExecutionContext
from ingestion.models import Artifact
from ingestion.models.enums import (
    ArtifactType,
    ArtifactLifecycleState,
    SerializationFormat,
    CompressionType,
)

import uuid
from datetime import datetime, timezone
from pathlib import Path


class StorageStage(BaseStage):

    name = "storage"

    def execute(
        self,
        context: ExecutionContext,
    ) -> ExecutionContext:

        provider_registry = context.get_service("provider")

        if provider_registry is None:
            raise RuntimeError(
                "Provider registry unavailable in execution context"
            )

        # Get provider name from options or use default
        provider_name = context.request.options.get(
            "storage_provider",
            "default",
        )

        # Resolve the provider
        storage_provider_class = provider_registry.resolve(provider_name)
        storage_provider = storage_provider_class()

        doc = context.document

        if doc is None:
            raise RuntimeError(
                "No document available for storage"
            )

        # Get chunks from stage outputs
        chunks = context.get_stage_output("chunking", [])
        if not chunks:
            chunks = context.get_stage_output("chunks", [])

        # Get evidence from stage outputs
        evidence = context.get_stage_output("evidence_mapping", [])
        if not evidence:
            evidence = context.get_stage_output("evidence", [])

        # Create artifact WITH document field
        artifact = Artifact(
            id=str(uuid.uuid4()),
            document=doc,  # REQUIRED - include the document
            storage_uri="",
            chunks=[
                chunk.id if hasattr(chunk, 'id') else str(chunk)
                for chunk in (chunks or [])
            ],
            evidence_ids=[
                ev.id if hasattr(ev, 'id') else str(ev)
                for ev in (evidence or [])
            ],
            provenance_id=(
                context.provenance.id
                if context.provenance
                else None
            ),
            artifact_type=ArtifactType.EXTRACTED_CONTENT,
            lifecycle_state=ArtifactLifecycleState.CREATED,
            serialization_format=SerializationFormat.JSON,
            compression=CompressionType.NONE,
            created_at=datetime.now(timezone.utc),
            updated_at=datetime.now(timezone.utc),
        )

        # Store the artifact using the provider
        uri = storage_provider.store_artifact(artifact)
        artifact.storage_uri = uri

        context.artifact = artifact

        # Record metrics
        context.add_stage_output(
            self.name,
            {
                "artifact_id": artifact.id,
                "storage_uri": uri,
                "status": "stored",
            }
        )

        return context
