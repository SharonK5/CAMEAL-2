"""
Ingestion operation adapters.

Operations define ingestion entry points.
Execution is delegated to runtime services.

Stage ordering is controlled exclusively
by ingestion policies.
"""

from .ingest_file import (
    ingest_file,
)

from .ingest_directory import (
    DirectoryIngestionOperation,
)

from .ingest_dataset import (
    DatasetIngestionOperation,
)

from .ingest_api import (
    APIIngestionOperation,
)

from .ingest_web import (
    WebIngestionOperation,
)

from .ingest_email import (
    EmailIngestionOperation,
)

from .ingest_database import (
    DatabaseIngestionOperation,
)

from .ingest_message_queue import (
    MessageQueueIngestionOperation,
)


__all__ = [

    "ingest_file",

    "DirectoryIngestionOperation",

    "DatasetIngestionOperation",

    "APIIngestionOperation",

    "WebIngestionOperation",

    "EmailIngestionOperation",

    "DatabaseIngestionOperation",

    "MessageQueueIngestionOperation",

]
