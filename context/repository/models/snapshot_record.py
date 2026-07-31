from dataclasses import dataclass, field
from typing import Dict, Any


@dataclass
class SnapshotRecord:
    context_id: str
    version: str
    timestamp: str
    checksum: str
    context: Dict[str, Any]
    provenance: Dict[str, Any]
    confidence: float
    metadata: Dict[str, Any] = field(default_factory=dict)
