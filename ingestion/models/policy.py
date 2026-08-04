# ingestion/models/policy.py
from pydantic import BaseModel
from typing import Dict, Any, Optional

class PolicySpec(BaseModel):
    file: str
    version: str
    required: bool = True
    validation_schema: Optional[str] = None

class PolicyManifest(BaseModel):
    version: str
    domain: str
    policies: Dict[str, PolicySpec]

class Policy(BaseModel):
    name: str
    spec: PolicySpec
    data: Dict[str, Any]   # the loaded YAML content
