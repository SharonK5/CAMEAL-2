# ingestion/events/ingestion_started.py
from datetime import datetime

class IngestionStartedEvent:
    def __init__(self, request_id: str, source: str):
        self.request_id = request_id
        self.source = source
        self.timestamp = datetime.utcnow()
