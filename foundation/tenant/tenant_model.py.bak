"""
Foundation — Tenant Model
Multi-tenancy primitive.
"""
from dataclasses import dataclass, field
from enum import Enum
from uuid import UUID, uuid4
from datetime import datetime, timezone
from typing import Optional

from knowledge.foundation.core.entity import Entity

class TenantType(str, Enum):
    GOVERNMENT = "government"
    NGO = "ngo"
    RESEARCH = "research"
    PRIVATE = "private"

@dataclass(kw_only=True)
class Tenant(Entity):
    name: str
    type: TenantType = TenantType.RESEARCH
    jurisdiction: str = ""
    active: bool = True
    metadata: dict = field(default_factory=dict)
