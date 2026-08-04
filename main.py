# main.py
from ingestion.runtime import bootstrap
from ingestion.registry.policy_registry import PolicyRegistry
from ingestion.api.ingestion_api import app
import uvicorn

if __name__ == "__main__":
    # Bootstrap with live policy reload
    bootstrap(enable_watcher=True)
    print("Policies loaded:", policy_registry.list_policies().keys())
    uvicorn.run(app, host="0.0.0.0", port=8000)
