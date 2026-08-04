from typing import Dict


class WorkflowSelector:
    """
    Maps intent to CAMEAL workflows.
    """

    def __init__(self, registry):
        self.registry = registry


    def select(
        self,
        intent: str,
        domain: str = None
    ) -> str:

        workflow = self.registry.resolve(
            intent=intent,
            domain=domain
        )

        if not workflow:
            return "general_analysis"

        return workflow
