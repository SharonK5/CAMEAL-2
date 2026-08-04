"""
ingestion/runtime/registry_manager.py

Central registry composition root for ingestion.

This module is the ONLY owner of ingestion registry instances.

Owned registries:
- StageRegistry
- WorkflowRegistry
- OperationRegistry
- PolicyRegistry
- ProviderRegistry
- ParserRegistry
- CapabilityRegistry
- ValidatorRegistry
- SchemaRegistry
- ArtifactCatalog

Responsibilities:
- instantiate registries exactly once
- expose typed registry access
- manage registry lifecycle

Does NOT:
- load policies
- register stages
- register workflows
- execute pipelines
- contain business logic
"""

from __future__ import annotations

from core.registry import RegistryManager
from core.enums import RegistryType

from ingestion.registry import (
    StageRegistry,
    WorkflowRegistry,
    OperationRegistry,
    PolicyRegistry,
    ProviderRegistry,
    ParserRegistry,
    CapabilityRegistry,
    ValidatorRegistry,
    SchemaRegistry,
    ArtifactCatalog,
)


class IngestionRegistryManager:
    """
    Registry composition root for ingestion subsystem.

    A single instance owns all registry objects.
    Other components must request registries from here.
    """

    def __init__(self) -> None:
        self._manager = RegistryManager()
        self._create_registries()


    def _create_registries(self) -> None:
        """
        Instantiate every ingestion registry exactly once.
        """

        registries = {
            RegistryType.STAGE.value: StageRegistry(),

            RegistryType.WORKFLOW.value: WorkflowRegistry(),

            RegistryType.OPERATION.value: OperationRegistry(),

            RegistryType.POLICY.value: PolicyRegistry(),

            RegistryType.PROVIDER.value: ProviderRegistry(),

            RegistryType.PARSER.value: ParserRegistry(),

            RegistryType.CAPABILITY.value: CapabilityRegistry(),

            RegistryType.VALIDATOR.value: ValidatorRegistry(),

            RegistryType.SCHEMA.value: SchemaRegistry(),

            RegistryType.ARTIFACT.value: ArtifactCatalog(),
        }


        for name, registry in registries.items():

            self._manager.add_registry(
                name,
                registry,
            )


    @property
    def manager(self) -> RegistryManager:
        """
        Access underlying core registry manager.
        """
        return self._manager


    def get_registry(self, name: str):
        """
        Generic registry lookup.
        """
        return self._manager.get_registry(name)


    # ==================================================
    # Typed registry accessors
    # ==================================================

    @property
    def stage(self) -> StageRegistry:

        return self._manager.get_registry_typed(
            RegistryType.STAGE.value,
            StageRegistry,
        )


    @property
    def workflow(self) -> WorkflowRegistry:

        return self._manager.get_registry_typed(
            RegistryType.WORKFLOW.value,
            WorkflowRegistry,
        )


    @property
    def operation(self) -> OperationRegistry:

        return self._manager.get_registry_typed(
            RegistryType.OPERATION.value,
            OperationRegistry,
        )


    @property
    def policy(self) -> PolicyRegistry:

        return self._manager.get_registry_typed(
            RegistryType.POLICY.value,
            PolicyRegistry,
        )


    @property
    def provider(self) -> ProviderRegistry:

        return self._manager.get_registry_typed(
            RegistryType.PROVIDER.value,
            ProviderRegistry,
        )


    @property
    def parser(self) -> ParserRegistry:

        return self._manager.get_registry_typed(
            RegistryType.PARSER.value,
            ParserRegistry,
        )


    @property
    def capability(self) -> CapabilityRegistry:

        return self._manager.get_registry_typed(
            RegistryType.CAPABILITY.value,
            CapabilityRegistry,
        )


    @property
    def validator(self) -> ValidatorRegistry:

        return self._manager.get_registry_typed(
            RegistryType.VALIDATOR.value,
            ValidatorRegistry,
        )


    @property
    def schema(self) -> SchemaRegistry:

        return self._manager.get_registry_typed(
            RegistryType.SCHEMA.value,
            SchemaRegistry,
        )


    @property
    def artifact(self) -> ArtifactCatalog:

        return self._manager.get_registry_typed(
            RegistryType.ARTIFACT.value,
            ArtifactCatalog,
        )


    # ==================================================
    # Lifecycle
    # ==================================================

    def initialize(self) -> None:
        """
        Initialize registry lifecycle hooks.

        This only calls registry.load().

        External loading logic belongs to bootstrap/services.
        """

        self._manager.initialize_all()



# ======================================================
# Singleton registry owner
# ======================================================

registry_manager = IngestionRegistryManager()
