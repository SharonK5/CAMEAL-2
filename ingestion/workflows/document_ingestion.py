# ingestion/workflows/document_ingestion.py

"""
Standard document ingestion workflow.

A workflow adapter identifies the workflow to execute.
Pipeline resolution and stage execution are handled by:

WorkflowRegistry
        |
PipelineService
        |
pipeline.yaml
        |
PipelineEngine
"""

from __future__ import annotations

from ingestion.contracts import ExecutionContext
from ingestion.models import IngestionRequest


WORKFLOW_NAME = "document"


def document_ingestion_workflow(
    request: IngestionRequest,
    engine,
    runtime,
) -> ExecutionContext:
    """
    Execute the document ingestion workflow.

    No stages are defined here.
    Stage ordering belongs exclusively to policies/pipeline.yaml.
    """

    context = ExecutionContext(
        request=request,
        services={
            "runtime": runtime,
        },
    )

    return engine.run(
        workflow_name=WORKFLOW_NAME,
        context=context,
    )
