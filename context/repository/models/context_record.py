from dataclasses import dataclass, field
from typing import Dict, Any, Optional


@dataclass
class ContextRecord:
    context_id: str
    current_version: str
    created_at: str
    updated_at: str
    archived: bool = False
    metadata: Dict[str, Any] = field(default_factory=dict)
