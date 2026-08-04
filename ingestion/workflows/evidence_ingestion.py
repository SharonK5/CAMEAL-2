from ingestion.contracts import ExecutionContext
from ingestion.models import IngestionRequest


def evidence_ingestion_workflow(
    request: IngestionRequest,
    engine,
    runtime,
) -> ExecutionContext:

    stage_names = runtime.workflow.get(
        "evidence"
    )

    context = ExecutionContext(
        request
    )

    return engine.run(
        stage_names,
        context,
    )
