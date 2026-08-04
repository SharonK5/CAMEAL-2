"""
CAMEAL Dynamic Execution Engine

Operation Resolver

Resolves an operation into its workflow definition.
"""

from __future__ import annotations

from .exceptions import (
    OperationNotFoundError,
    WorkflowNotFoundError,
)


class OperationResolver:
    """
    Resolves an operation descriptor into
    a workflow definition.
    """

    def __init__(
        self,
        operation_registry,
        workflow_loader,
    ):
        self._operations = operation_registry
        self._workflow_loader = workflow_loader

    def resolve(self, operation_name: str):
        """
        Resolve an operation into a workflow.
        """

        descriptor = self._operations.resolve(
            operation_name
        )

        if descriptor is None:
            raise OperationNotFoundError(
                operation_name
            )

        workflow = self._workflow_loader.load(
            descriptor.workflow
        )

        if workflow is None:
            raise WorkflowNotFoundError(
                descriptor.workflow
            )

        return descriptor, workflow
