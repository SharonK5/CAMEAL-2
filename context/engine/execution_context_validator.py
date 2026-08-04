"""
Execution context validator – validates ExecutionContext objects.
"""

from .execution_context import ExecutionContext
from ..exceptions.exceptions import ContextValidationError


class ExecutionContextValidator:
    """
    Validates that an ExecutionContext has required fields.
    """

    def validate(self, context: ExecutionContext) -> None:
        if not context.request:
            raise ContextValidationError("Request context is required")
        if not context.request.identity:
            raise ContextValidationError("Identity is required")
        if not context.request.operation:
            raise ContextValidationError("Operation is required")
