"""
Operation registration.

Operations are executable ingestion entry points.

They do not define:
- pipeline ordering
- stage sequences
- business rules

Those remain externalized in policies.
"""

from ingestion.operations import (
    ingest_file,
    DirectoryIngestionOperation,
    DatasetIngestionOperation,
    APIIngestionOperation,
    WebIngestionOperation,
    EmailIngestionOperation,
    DatabaseIngestionOperation,
    MessageQueueIngestionOperation,
)


def register_operations(
    operation_registry,
):
    """
    Register all supported ingestion operations.
    """


    operations = {

        "ingest_file": ingest_file,

        "ingest_directory": DirectoryIngestionOperation,

        "ingest_dataset": DatasetIngestionOperation,

        "ingest_api": APIIngestionOperation,

        "ingest_web": WebIngestionOperation,

        "ingest_email": EmailIngestionOperation,

        "ingest_database": DatabaseIngestionOperation,

        "ingest_message_queue": MessageQueueIngestionOperation,

    }


    for name, operation in operations.items():

        operation_registry.register(
            name,
            operation,
            replace=True,
        )
