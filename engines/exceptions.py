"""
Dynamic Execution Engine Exceptions.
"""


class DynamicExecutionError(Exception):
    """
    Base engine exception.
    """


# ---------------------------------------------------------------------
# Resolution
# ---------------------------------------------------------------------

class OperationNotFoundError(
    DynamicExecutionError
):

    def __init__(self, operation: str):

        super().__init__(
            f"Unknown operation: '{operation}'."
        )


class WorkflowNotFoundError(
    DynamicExecutionError
):

    def __init__(self, workflow: str):

        super().__init__(
            f"Workflow '{workflow}' not found."
        )


class StageNotFoundError(
    DynamicExecutionError
):

    def __init__(self, stage: str):

        super().__init__(
            f"Stage '{stage}' not registered."
        )


# ---------------------------------------------------------------------
# Planning
# ---------------------------------------------------------------------

class DependencyResolutionError(
    DynamicExecutionError
):

    pass


class InvalidWorkflowError(
    DynamicExecutionError
):

    pass


# ---------------------------------------------------------------------
# Runtime
# ---------------------------------------------------------------------

class ExecutionFailedError(
    DynamicExecutionError
):

    pass


class TransactionError(
    DynamicExecutionError
):

    pass


class PluginError(
    DynamicExecutionError
):

    pass


class GovernanceViolationError(
    DynamicExecutionError
):

    pass
