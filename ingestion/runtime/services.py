"""
Runtime service facade.

Provides stages and components with access
to runtime-managed services.

Does not own lifecycle.
Does not create registries.
"""

from __future__ import annotations


class RuntimeServices:
    """
    Runtime dependency boundary.

    Workflows inject this object into ExecutionContext.
    Stages consume services through this facade.
    """


    def __init__(self, runtime):

        self.runtime = runtime

        # execution
        self.stage = runtime.stage
        self.workflow = runtime.workflow
        self.operation = runtime.operation

        # governance
        self.policy = runtime.policy
        self.validator = runtime.validator
        self.schema = runtime.schema

        # infrastructure
        self.provider = runtime.provider
        self.parser = runtime.parser

        # metadata/runtime state
        self.capability = runtime.capability
        self.artifact = runtime.artifact
