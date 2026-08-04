# ingestion/events/artifact_created.py
from datetime import datetime

class ArtifactCreatedEvent:
    def __init__(self, artifact_id: str):
        self.artifact_id = artifact_id
        self.timestamp = datetime.utcnow()
