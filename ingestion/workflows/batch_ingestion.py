from __future__ import annotations

from ingestion.runtime.pipeline_engine import PipelineEngine
from ingestion.contracts import ExecutionContext
from ingestion.models import IngestionRequest


def inject_runtime_services(
    context,
    runtime,
):

    services = {
        "stage": runtime.stage,
        "workflow": runtime.workflow,
        "operation": runtime.operation,
        "policy": runtime.policy,
        "provider": runtime.provider,
        "parser": runtime.parser,
        "validator": runtime.validator,
        "artifact": runtime.artifact,
    }


    for name, service in services.items():
        context.add_service(
            name,
            service,
        )


def batch_ingestion_workflow(
    request: IngestionRequest,
    engine: PipelineEngine,
    runtime,
):

    stage_names = runtime.workflow.resolve(
        "batch"
    )

    context = ExecutionContext(
        request=request
    )

    inject_runtime_services(
        context,
        runtime,
    )


    return engine.run(
        stage_names,
        context,
    )
