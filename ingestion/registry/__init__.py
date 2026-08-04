# ingestion/registry/__init__.py

"""
Ingestion registry public API.

Registries expose runtime lookup and registration capabilities.
Domain models remain owned by ingestion.models.
"""

from core.registry import (
    BaseRegistry,
    RegistryCategory,
    RegistryInfo,
    RegistryItem,
    RegistryManager,
)


# ======================================================
# Infrastructure
# ======================================================

from .infrastructure.provider_registry import (
    ProviderRegistry,
)

from .infrastructure.parser_registry import (
    ParserRegistry,
)

from .infrastructure.connector_registry import (
    ConnectorRegistry,
)


# ======================================================
# Execution
# ======================================================

from .execution.capability_registry import (
    CapabilityRegistry,
    CapabilityDefinition,
)

from .execution.stage_registry import (
    StageRegistry,
)

from .execution.workflow_registry import (
    WorkflowRegistry,
)

from .execution.operation_registry import (
    OperationRegistry,
    OperationDefinition,
)


# ======================================================
# Models
# ======================================================

from ingestion.models.workflow import (
    WorkflowDefinition,
)


# ======================================================
# Governance
# ======================================================

from .governance.policy_registry import (
    PolicyRegistry,
)

from .governance.validator_registry import (
    ValidatorRegistry,
)

from .governance.schema_registry import (
    SchemaRegistry,
)


# ======================================================
# Runtime
# ======================================================

from .runtime.artifact_catalog import (
    ArtifactCatalog,
)


__all__ = [

    # Core

    "BaseRegistry",
    "RegistryCategory",
    "RegistryInfo",
    "RegistryItem",
    "RegistryManager",


    # Infrastructure

    "ProviderRegistry",
    "ParserRegistry",
    "ConnectorRegistry",


    # Execution

    "CapabilityRegistry",
    "CapabilityDefinition",
    "StageRegistry",
    "WorkflowRegistry",
    "OperationRegistry",
    "OperationDefinition",


    # Models

    "WorkflowDefinition",


    # Governance

    "PolicyRegistry",
    "ValidatorRegistry",
    "SchemaRegistry",


    # Runtime

    "ArtifactCatalog",
]
