"""
Integration test for file ingestion execution path.

Validates:

ingest_file()
    ->
RuntimeExecutor
    ->
WorkflowRegistry
    ->
PolicyRegistry
    ->
PipelineEngine
    ->
StageRegistry
    ->
Stages
"""

from pathlib import Path

import pytest

from ingestion.operations import ingest_file
from ingestion.runtime.bootstrap import bootstrap


@pytest.fixture
def runtime():
    """
    Build complete ingestion runtime.
    """
    return bootstrap()


def test_ingest_file_execution(
    runtime,
    tmp_path: Path,
):
    """
    Verify a document executes through the
    complete ingestion runtime pipeline.
    """

    # -------------------------------------------------
    # Arrange
    # -------------------------------------------------

    document = tmp_path / "sample.txt"

    document.write_text(
        "CAMEAL ingestion integration test document.",
        encoding="utf-8",
    )


    # -------------------------------------------------
    # Act
    # -------------------------------------------------

    result = ingest_file(
        source_path=str(document),
        runtime=runtime,
    )


    # -------------------------------------------------
    # Assert
    # -------------------------------------------------

    assert result.success is True

    assert result.errors == []

    assert isinstance(
        result.artifact_ids,
        list,
    )
