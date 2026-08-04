"""
Workflow Validator

Validates workflow definitions before registration.
"""

from typing import Dict


class WorkflowValidator:

    REQUIRED_KEYS = (
        "workflow",
        "version",
        "stages",
    )

    def validate(
        self,
        workflow: Dict
    ) -> None:

        for key in self.REQUIRED_KEYS:

            if key not in workflow:

                raise ValueError(
                    f"Missing workflow field: {key}"
                )

        if not isinstance(
            workflow["stages"],
            list
        ):
            raise TypeError(
                "'stages' must be a list."
            )

        for stage in workflow["stages"]:

            if "id" not in stage:
                raise ValueError(
                    "Each stage requires an 'id'."
                )

            if "component" not in stage:
                raise ValueError(
                    "Each stage requires a 'component'."
                )
