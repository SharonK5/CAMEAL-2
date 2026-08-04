# ingestion/adapters/api.py
class APIAdapter:
    def post(self, url: str, data: dict) -> dict:
        return {"status": "success"}
