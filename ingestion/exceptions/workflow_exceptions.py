# ingestion/exceptions/workflow_exceptions.py
class WorkflowError(Exception):
    """Base workflow exception."""
    pass

class WorkflowExecutionError(WorkflowError):
    """Raised when a workflow fails."""
    pass
