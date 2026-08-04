from __future__ import annotations

from ingestion.models import (
    IngestionRequest,
    IngestionResult,
)


def ingest_file(
    source_path: str,
    options=None,
    runtime=None,
) -> IngestionResult:
    """
    Execute single-file document ingestion.

    Operations are thin adapters.
    Runtime owns workflow resolution and execution.
    """

    if runtime is None:
        raise ValueError(
            "runtime is required"
        )


    request = IngestionRequest(
        source_uri=f"file://{source_path}",
        source_type="file",
        ingestion_type="document",
        options=options or {},
    )


    try:

        return runtime.executor.execute_and_return_result(
            workflow_name="document",
            request=request,
        )


    except Exception as exc:

        return IngestionResult(
            success=False,
            errors=[
                str(exc)
            ],
        )
