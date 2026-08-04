"""
Repository architecture enumerations.
"""

from enum import Enum


class RepositoryType(str, Enum):

    DOCUMENT = "document"

    EVIDENCE = "evidence"

    KNOWLEDGE = "knowledge"

    VECTOR = "vector"

    GRAPH = "graph"

    METADATA = "metadata"

    MODEL = "model"

    AUDIT = "audit"



class RepositoryBackend(str, Enum):

    MEMORY = "memory"

    SQLITE = "sqlite"

    POSTGRES = "postgres"

    OBJECT_STORAGE = "object_storage"

    VECTOR_DATABASE = "vector_database"



class RepositoryOperation(str, Enum):

    CREATE = "create"

    READ = "read"

    UPDATE = "update"

    DELETE = "delete"

    SEARCH = "search"

    VERSION = "version"
