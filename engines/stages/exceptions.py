class StageException(Exception):
    """
    Base stage exception.
    """
    pass



class StageConfigurationError(StageException):
    """
    Invalid stage configuration.
    """
    pass



class StageExecutionError(StageException):
    """
    Runtime execution failure.
    """
    pass



class StageValidationError(StageException):
    """
    Input validation failure.
    """
    pass



class StageDependencyError(StageException):
    """
    Required dependency unavailable.
    """
    pass
