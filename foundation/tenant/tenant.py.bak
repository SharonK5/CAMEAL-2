"""
Tenant – logical isolation boundary with ownership and type.
"""

from dataclasses import dataclass
from enum import Enum
from typing import Optional
import uuid


class TenantType(str, Enum):
    GOVERNMENT = "government"
    INSTITUTION = "institution"
    ENTERPRISE = "enterprise"
    COMMUNITY = "community"


@dataclass(frozen=True)
class Tenant:
    """A tenant representing an ownership boundary."""

    tenant_id: uuid.UUID
    tenant_type: TenantType
    isolation: str = "logical"  # only logical isolation supported in this foundation

    @classmethod
    def create(cls, tenant_type: TenantType) -> "Tenant":
        return cls(tenant_id=uuid.uuid4(), tenant_type=tenant_type)

    def __str__(self) -> str:
        return f"Tenant({self.tenant_id}, {self.tenant_type})"
