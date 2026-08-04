from ingestion.models.workflow import WorkflowDefinition


def register_workflows(workflow_registry):

    workflows = [

        WorkflowDefinition(
            name="document",
            policy="pipeline",
            pipeline="document",
            description="Document ingestion workflow",
        ),

        WorkflowDefinition(
            name="batch",
            policy="pipeline",
            pipeline="batch",
            description="Batch ingestion workflow",
        ),

        WorkflowDefinition(
            name="evidence",
            policy="pipeline",
            pipeline="evidence",
            description="Evidence ingestion workflow",
        ),
    ]

    for workflow in workflows:

        workflow_registry.register_workflow(
            workflow,
            replace=True,
        )
