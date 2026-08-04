# ingestion/models/enums.py
"""
Canonical storage enumerations.

Defines stable storage concepts used across CAMEAL subsystems.

Storage behaviour, retention periods, providers,
and deployment settings belong in policies/configuration.
"""

from enum import Enum


class StorageProviderType(str, Enum):
    """
    Storage backend category.
    """

    LOCAL = "local"
    FILESYSTEM = "filesystem"
    OBJECT_STORAGE = "object_storage"
    DATABASE = "database"
    VECTOR_STORE = "vector_store"
    GRAPH_STORE = "graph_store"
    ARCHIVE = "archive"


class StorageBackend(str, Enum):
    """
    Concrete storage technology identifiers.

    Providers are resolved through registries.
    """

    LOCAL_FILESYSTEM = "local_filesystem"

    S3 = "s3"
    AZURE_BLOB = "azure_blob"
    GOOGLE_CLOUD_STORAGE = "gcs"
    MINIO = "minio"

    POSTGRESQL = "postgresql"
    SQLITE = "sqlite"

    FAISS = "faiss"
    CHROMA = "chroma"
    QDRANT = "qdrant"
    WEAVIATE = "weaviate"

    NEO4J = "neo4j"


class ArtifactType(str, Enum):
    """
    Types of artifacts produced or managed by CAMEAL.
    """

    SOURCE_DOCUMENT = "source_document"
    EXTRACTED_CONTENT = "extracted_content"
    NORMALIZED_DOCUMENT = "normalized_document"
    OCR_OUTPUT = "ocr_output"
    CHUNK_SET = "chunk_set"
    EMBEDDING = "embedding"
    EVIDENCE_OBJECT = "evidence_object"
    METADATA = "metadata"
    MODEL_ARTIFACT = "model_artifact"
    REPORT = "report"
    INDEX = "index"
    TEMPORARY = "temporary"


class ArtifactLifecycleState(str, Enum):
    """
    Artifact lifecycle states.
    """

    CREATED = "created"
    INGESTED = "ingested"
    PROCESSED = "processed"
    VALIDATED = "validated"
    APPROVED = "approved"
    PUBLISHED = "published"
    ARCHIVED = "archived"
    EXPIRED = "expired"
    DELETED = "deleted"


class RetentionClass(str, Enum):
    """
    Retention categories.

    Actual duration is policy-controlled.
    """

    TEMPORARY = "temporary"
    STANDARD = "standard"
    LONG_TERM = "long_term"
    REGULATORY = "regulatory"
    PERMANENT = "permanent"


class StorageAccessMode(str, Enum):
    """
    Access patterns.
    """

    READ_ONLY = "read_only"
    WRITE_ONLY = "write_only"
    READ_WRITE = "read_write"
    APPEND_ONLY = "append_only"


class StorageSecurityClass(str, Enum):
    """
    Storage protection classification.
    """

    PUBLIC = "public"
    INTERNAL = "internal"
    CONFIDENTIAL = "confidential"
    RESTRICTED = "restricted"
    SENSITIVE = "sensitive"


class StorageOperation(str, Enum):
    """
    Standard storage operations.

    Useful for events, audit logs, and permissions.
    """

    CREATE = "create"
    READ = "read"
    UPDATE = "update"
    DELETE = "delete"
    ARCHIVE = "archive"
    RESTORE = "restore"
    MOVE = "move"
    COPY = "copy"
    VERIFY = "verify"


class SerializationFormat(str, Enum):
    """
    Artifact serialisation formats.
    """

    JSON = "json"
    YAML = "yaml"
    CSV = "csv"
    PARQUET = "parquet"
    TEXT = "text"
    BINARY = "binary"
    PDF = "pdf"
    XML = "xml"


class CompressionType(str, Enum):
    """
    Compression formats.
    """

    NONE = "none"
    ZIP = "zip"
    GZIP = "gzip"
    ZSTD = "zstd"
    LZ4 = "lz4"
