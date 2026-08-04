"""
exceptions.py

CAMEAL Registry Engine Exceptions

Provides domain-specific exceptions for:
- Registry loading failures
- Registry schema problems
- Resolution failures
- Version conflicts
- Hierarchy inconsistencies
- Validation errors
"""


# ============================================================
# Base Exception
# ============================================================

class RegistryException(Exception):
    """
    Base exception for all Registry Engine errors.
    """

    def __init__(
        self,
        message: str,
        code: str = "REGISTRY_ERROR",
        details: dict | None = None,
    ):

        self.message = message
        self.code = code
        self.details = details or {}

        super().__init__(self.message)

    def to_dict(self):

        return {
            "error": self.code,
            "message": self.message,
            "details": self.details,
        }


# ============================================================
# Loading Exceptions
# ============================================================

class RegistryLoadException(RegistryException):
    """
    Raised when registry files cannot be loaded.
    """

    def __init__(
        self,
        message="Unable to load registry.",
        details=None,
    ):

        super().__init__(
            message,
            code="REGISTRY_LOAD_ERROR",
            details=details,
        )


class RegistryFileNotFoundException(RegistryLoadException):
    """
    Registry source file does not exist.
    """

    def __init__(self, path):

        super().__init__(
            message=f"Registry file not found: {path}",
            details={
                "path": str(path)
            },
        )


class RegistryFormatException(RegistryLoadException):
    """
    Registry format is invalid.
    """

    def __init__(
        self,
        registry,
        reason,
    ):

        super().__init__(
            message=(
                f"Invalid registry format: {registry}"
            ),
            details={
                "registry": registry,
                "reason": reason,
            },
        )


# ============================================================
# Schema Exceptions
# ============================================================

class RegistrySchemaException(RegistryException):
    """
    Registry does not conform to required schema.
    """

    def __init__(
        self,
        registry,
        errors,
    ):

        super().__init__(
            message=(
                f"Registry schema validation failed: {registry}"
            ),
            code="REGISTRY_SCHEMA_ERROR",
            details={
                "registry": registry,
                "errors": errors,
            },
        )


# ============================================================
# Resolution Exceptions
# ============================================================

class RegistryResolutionException(RegistryException):
    """
    Base class for resolution errors.
    """


class RegistryEntryNotFoundException(
    RegistryResolutionException
):
    """
    Requested registry entity does not exist.
    """

    def __init__(
        self,
        dimension,
        value,
    ):

        super().__init__(
            message=(
                f"Registry entry not found: "
                f"{dimension}/{value}"
            ),
            code="REGISTRY_ENTRY_NOT_FOUND",
            details={
                "dimension": dimension,
                "value": value,
            },
        )


class AmbiguousRegistryEntryException(
    RegistryResolutionException
):
    """
    Value matches multiple registry entries.
    """

    def __init__(
        self,
        dimension,
        value,
        matches,
    ):

        super().__init__(
            message=(
                f"Ambiguous registry entry: "
                f"{value}"
            ),
            code="REGISTRY_AMBIGUOUS_ENTRY",
            details={
                "dimension": dimension,
                "value": value,
                "matches": matches,
            },
        )


# ============================================================
# Identifier Exceptions
# ============================================================

class InvalidIdentifierException(
    RegistryException
):
    """
    Registry identifier is invalid.
    """

    def __init__(
        self,
        identifier_type,
        value,
    ):

        super().__init__(
            message=(
                f"Invalid identifier: "
                f"{identifier_type}:{value}"
            ),
            code="INVALID_IDENTIFIER",
            details={
                "identifier_type": identifier_type,
                "value": value,
            },
        )


# ============================================================
# Hierarchy Exceptions
# ============================================================

class RegistryHierarchyException(
    RegistryException
):
    """
    Base hierarchy error.
    """


class ParentNotFoundException(
    RegistryHierarchyException
):
    """
    Parent entity referenced but missing.
    """

    def __init__(
        self,
        entity,
        parent,
    ):

        super().__init__(
            message=(
                f"Parent not found for {entity}: {parent}"
            ),
            code="PARENT_NOT_FOUND",
            details={
                "entity": entity,
                "parent": parent,
            },
        )


class CircularHierarchyException(
    RegistryHierarchyException
):
    """
    Circular parent-child relationship detected.
    """

    def __init__(
        self,
        chain,
    ):

        super().__init__(
            message=(
                "Circular hierarchy detected."
            ),
            code="CIRCULAR_HIERARCHY",
            details={
                "chain": chain,
            },
        )


# ============================================================
# Version Exceptions
# ============================================================

class RegistryVersionException(
    RegistryException
):
    """
    Registry version incompatibility.
    """


class UnsupportedRegistryVersionException(
    RegistryVersionException
):
    """
    Registry version is unsupported.
    """

    def __init__(
        self,
        version,
        supported_versions,
    ):

        super().__init__(
            message=(
                f"Unsupported registry version: {version}"
            ),
            code="UNSUPPORTED_VERSION",
            details={
                "version": version,
                "supported_versions": supported_versions,
            },
        )


class RegistryMigrationException(
    RegistryVersionException
):
    """
    Registry migration failed.
    """

    def __init__(
        self,
        source_version,
        target_version,
        reason,
    ):

        super().__init__(
            message=(
                "Registry migration failed."
            ),
            code="REGISTRY_MIGRATION_ERROR",
            details={
                "source": source_version,
                "target": target_version,
                "reason": reason,
            },
        )


# ============================================================
# Cache Exceptions
# ============================================================

class RegistryCacheException(
    RegistryException
):
    """
    Cache operation failed.
    """


class RegistryCacheInvalidException(
    RegistryCacheException
):
    """
    Cached registry is invalid or stale.
    """

    def __init__(
        self,
        registry,
    ):

        super().__init__(
            message=(
                f"Invalid cache entry: {registry}"
            ),
            code="INVALID_CACHE",
            details={
                "registry": registry,
            },
        )
