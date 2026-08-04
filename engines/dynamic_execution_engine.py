from .execution_context import ExecutionContext
from .execution_result import ExecutionResult


class DynamicExecutionEngine:
    """
    CAMEAL Runtime Execution Kernel.

    Responsible for:
    - resolving workflows
    - building execution plans
    - executing stages
    - managing execution state
    - publishing events
    """

    def __init__(
        self,
        workflow_loader,
        pipeline_builder,
        dispatcher,
        registry_manager,
        event_dispatcher,
        transaction_manager
    ):

        self.workflow_loader = workflow_loader
        self.pipeline_builder = pipeline_builder
        self.dispatcher = dispatcher
        self.registry_manager = registry_manager
        self.events = event_dispatcher
        self.transactions = transaction_manager


    def execute(
        self,
        operation: str,
        payload,
        metadata=None
    ) -> ExecutionResult:


        context = ExecutionContext(
            operation=operation,
            payload=payload,
            metadata=metadata
        )


        self.events.publish(
            "ExecutionStarted",
            context
        )


        workflow = (
            self.workflow_loader.load(
                operation
            )
        )


        plan = (
            self.pipeline_builder.build(
                workflow
            )
        )


        with self.transactions.begin(context):

            result = (
                self.dispatcher.execute(
                    plan,
                    context
                )
            )


        self.events.publish(
            "ExecutionCompleted",
            result
        )


        return ExecutionResult.success(
            result
        )
