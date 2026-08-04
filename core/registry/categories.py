# core/registry/categories.py
"""
Canonical registry categories.

Registry categories describe the architectural role of a registry,
not the type of objects it stores.
"""

from enum import Enum


class RegistryCategory(str, Enum):
    # Core platform services shared across subsystems
    INFRASTRUCTURE = "infrastructure"

    # Executable capabilities
    EXECUTION = "execution"

    # AI reasoning, routing and adaptation
    INTELLIGENCE = "intelligence"

    # Policies, rules and oversight
    GOVERNANCE = "governance"

    # Runtime state and transient objects
    RUNTIME = "runtime"

    # Domain knowledge and semantic assets
    KNOWLEDGE = "knowledge"

    # Security and trust
    SECURITY = "security"

    # Observability
    OBSERVABILITY = "observability"

    # External integrations
    INTEGRATION = "integration"
