from dataclasses import dataclass, field
from typing import Optional


@dataclass
class VersionRecord:
    context_id: str
    version: str
    parent_version: Optional[str]
    created_at: str
    created_by: str
    change_summary: str
