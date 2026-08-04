from typing import Dict

from ..operations.operation_descriptor import (
    OperationDescriptor
)


class OperationRegistry:
    """
    Immutable operation registry.

    Registered operations cannot be mutated.
    """

    def __init__(self):

        self._operations: Dict[
            str,
            OperationDescriptor
        ] = {}


    def register(
        self,
        operation: OperationDescriptor
    ):

        operation.validate()

        key = operation.identity


        if key in self._operations:

            raise ValueError(
                f"Operation already exists: {key}"
            )


        self._operations[key] = operation



    def resolve(
        self,
        name: str,
        version: str | None = None
    ):

        if version:

            key = (
                f"{name}:{version}"
            )

            return self._operations[key]


        versions = [
            op
            for op in self._operations.values()
            if op.name == name
        ]


        if not versions:

            raise KeyError(
                f"Unknown operation {name}"
            )


        return sorted(
            versions,
            key=lambda x: x.version,
            reverse=True
        )[0]
