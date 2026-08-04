"""
Storage ontology.
"""

from enum import Enum


class StorageType(str, Enum):

    FILESYSTEM = "filesystem"

    OBJECT = "object"

    DATABASE = "database"

    VECTOR = "vector"

    GRAPH = "graph"



class StorageTier(str, Enum):

    HOT = "hot"

    WARM = "warm"

    COLD = "cold"

    ARCHIVE = "archive"



class StorageOperation(str, Enum):

    STORE = "store"

    RETRIEVE = "retrieve"

    DELETE = "delete"

    BACKUP = "backup"

    RESTORE = "restore"
