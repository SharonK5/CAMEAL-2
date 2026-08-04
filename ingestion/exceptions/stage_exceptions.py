# ingestion/exceptions/stage_exceptions.py
class StageError(Exception):
    """Base stage exception."""
    pass

class StageExecutionError(StageError):
    """Raised when a stage fails during execution."""
    pass

class StageNotFoundError(StageError):
    """Raised when a stage is not registered."""
    pass
