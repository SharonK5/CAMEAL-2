# ingestion/events/ingestion_completed.py
from datetime import datetime

class IngestionCompletedEvent:
    def __init__(self, request_id: str, success: bool):
        self.request_id = request_id
        self.success = success
        self.timestamp = datetime.utcnow()
