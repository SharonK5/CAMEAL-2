# ingestion/api/ingestion_api.py
from fastapi import FastAPI, HTTPException
from .request_models import IngestRequest
from ingestion.operations import ingest_file, ingest_directory
from ingestion.models import IngestionResult

app = FastAPI(title="Ingestion API", version="1.0.0")

@app.post("/ingest", response_model=IngestionResult)
async def ingest(request: IngestRequest):
    if request.source_type == "file":
        result = ingest_file(request.source_uri, request.options)
    elif request.source_type == "directory":
        result = ingest_directory(request.source_uri)
    else:
        raise HTTPException(status_code=400, detail="Unsupported source_type")
    if not result.success:
        raise HTTPException(status_code=500, detail=result.errors)
    return result

@app.get("/health")
async def health():
    return {"status": "ok"}
