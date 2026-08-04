# ingestion/operations/ingest_stream.py
from ingestion.models import IngestionResult

def ingest_stream(stream_uri: str) -> IngestionResult:
    return IngestionResult(success=True, message="Stream ingestion not implemented")
