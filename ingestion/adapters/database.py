# ingestion/adapters/database.py
class DatabaseAdapter:
    def save_artifact(self, artifact_data: dict) -> str:
        return "db://artifact/123"
