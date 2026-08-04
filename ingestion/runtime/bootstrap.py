"""
CAMEAL Ingestion Runtime Bootstrap

Composition root lifecycle coordinator.

Responsibilities:
- load external policies
- register runtime components
- initialize owned registries
- compose execution services

Does NOT:
- create registry implementations
- define ingestion policies
- execute pipelines
"""

from __future__ import annotations

from pathlib import Path

from ingestion.runtime.registry_manager import (
    registry_manager,
)

from ingestion.policies.loader import (
    PolicyLoader,
)


_BOOTSTRAPPED = False


class IngestionRuntime:
    """
    Runtime facade.

    Holds registry access and executable services.

    Registry ownership remains inside
    IngestionRegistryManager.
    """

    def __init__(
        self,
        registries,
        executor,
    ):
        self._registries = registries
        self.executor = executor


    @property
    def stage(self):
        return self._registries.stage


    @property
    def workflow(self):
        return self._registries.workflow


    @property
    def policy(self):
        return self._registries.policy


    @property
    def parser(self):
        return self._registries.parser


    @property
    def operation(self):
        return self._registries.operation


    @property
    def validator(self):
        return self._registries.validator


    @property
    def artifact(self):
        return self._registries.artifact



_runtime = None



def load_policies() -> None:
    """
    Load external YAML policies into PolicyRegistry.
    """

    policy_path = Path(
        "ingestion/policies"
    )

    if not policy_path.exists():
        raise FileNotFoundError(
            f"Policy directory missing: {policy_path}"
        )


    loader = PolicyLoader()

    policies = loader.load_directory(
        policy_path
    )


    policy_registry = registry_manager.policy


    for policy in policies:

        policy_registry.register_policy(
            policy,
            replace=True,
        )



def bootstrap():

    """
    Initialize ingestion runtime.

    Returns:
        IngestionRuntime
    """

    global _BOOTSTRAPPED
    global _runtime


    if _BOOTSTRAPPED:
        return _runtime


    from ingestion.runtime.setup import (
        register_runtime_components,
    )

    from ingestion.services.pipeline_service import (
        PipelineService,
    )

    from ingestion.runtime.pipeline_engine import (
        PipelineEngine,
    )

    from ingestion.runtime.runtime_executor import (
        RuntimeExecutor,
    )


    # ----------------------------------------------
    # Load external configuration
    # ----------------------------------------------

    load_policies()


    # ----------------------------------------------
    # Register runtime components
    # ----------------------------------------------

    register_runtime_components(
        registry_manager
    )


    registry_manager.initialize()


    # ----------------------------------------------
    # Compose execution services
    # ----------------------------------------------

    pipeline_service = PipelineService(
        workflow_registry=registry_manager.workflow,
        policy_registry=registry_manager.policy,
    )


    pipeline_engine = PipelineEngine(
        stage_registry=registry_manager.stage,
        pipeline_service=pipeline_service,
    )


    executor = RuntimeExecutor(
        registries=registry_manager,
        pipeline_engine=pipeline_engine,
    )


    # ----------------------------------------------
    # Runtime facade
    # ----------------------------------------------

    _runtime = IngestionRuntime(
        registries=registry_manager,
        executor=executor,
    )


    _BOOTSTRAPPED = True


    return _runtime
