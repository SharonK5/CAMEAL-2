from ingestion.models import IngestionRequest
from ingestion.workflows.document_ingestion import (
    document_ingestion_workflow,
)
from ingestion.workflows.batch_ingestion import (
    batch_ingestion_workflow,
)


def adaptive_ingestion_workflow(
    request: IngestionRequest,
    engine,
    runtime,
):
    """
    Selects the appropriate ingestion workflow.

    Runtime owns registries.
    Workflow selection remains orchestration only.
    """

    if request.source_type == "file":

        return document_ingestion_workflow(
            request,
            engine,
            runtime,
        )


    if request.source_type == "directory":

        return batch_ingestion_workflow(
            request,
            engine,
            runtime,
        )


    raise ValueError(
        f"No workflow for source type: {request.source_type}"
    )
