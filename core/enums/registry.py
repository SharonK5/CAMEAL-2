"""
Canonical registry identifiers.

Defines the registry types used across CAMEAL subsystems.

RegistryType identifies WHAT registry is being accessed.
RegistryCategory identifies the ARCHITECTURAL ROLE of that registry.
"""

from enum import Enum


class RegistryType(str, Enum):
    """
    Canonical registry names.

    These values are used for registry resolution,
    dependency injection, and subsystem composition.
    """

    STAGE = "stage"

    WORKFLOW = "workflow"

    OPERATION = "operation"

    POLICY = "policy"

    PROVIDER = "provider"

    PARSER = "parser"

    CAPABILITY = "capability"

    VALIDATOR = "validator"

    SCHEMA = "schema"

    ARTIFACT = "artifact"
