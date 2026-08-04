from pathlib import Path

from ingestion.policies.loader import PolicyLoader
from ingestion.registry.execution.workflow_registry import (
    WorkflowRegistry,
)

from ingestion.models.workflow import WorkflowDefinition


def test_workflow_resolves_pipeline():
    """
    Verify that a workflow resolves to the correct pipeline policy
    and that the pipeline policy defines the expected stage sequence.
    """

    loader = PolicyLoader()

    pipeline_policy = loader.load_file(
        Path("ingestion/policies/pipeline.yaml")
    )


    registry = WorkflowRegistry()


    workflow = WorkflowDefinition(
        name="document",
        policy="pipeline",
        pipeline="document",
        description="Standard document ingestion workflow",
    )


    registry.register_workflow(
        workflow,
        replace=True,
    )


    resolved = registry.resolve_workflow(
        "document"
    )


    assert resolved.name == "document"

    assert resolved.policy == "pipeline"

    assert resolved.pipeline == "document"


    assert "pipelines" in pipeline_policy.data


    pipelines = pipeline_policy.data["pipelines"]


    assert "document" in pipelines


    stages = pipelines["document"]["stages"]


    assert stages[0] == "acquisition"

    assert stages[-1] == "storage"
