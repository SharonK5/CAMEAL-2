# repository/foundation/exceptions.py
"""
Repository-specific exceptions.
"""


class RepositoryError(Exception):
    """Base exception for all repository errors."""
    pass


class EntityNotFoundError(RepositoryError):
    """Raised when an entity is not found."""
    pass


class DuplicateEntityError(RepositoryError):
    """Raised when a duplicate entity is stored."""
    pass


class ValidationError(RepositoryError):
    """Raised when validation fails."""
    pass


class StorageError(RepositoryError):
    """Raised when storage operations fail."""
    pass


class SearchError(RepositoryError):
    """Raised when search operations fail."""
    pass


class SectorNotFoundError(RepositoryError):
    """Raised when a sector configuration is not found."""
    pass


class RepositoryNotInitializedError(RepositoryError):
    """Raised when an operation is attempted before start()."""
    pass
