"""
Foundation — Tenant Context
Runtime tenant context for isolation.
"""
from dataclasses import dataclass
from enum import Enum
from uuid import UUID
from datetime import datetime, timezone
from typing import Optional

class TenantScope(str, Enum):
    READ = "read"
    WRITE = "write"
    ADMIN = "admin"

@dataclass
class TenantContext:
    """Runtime tenant context for isolation."""
    tenant_id: UUID
    scope: TenantScope = TenantScope.READ
    expiry: Optional[datetime] = None

    def is_expired(self) -> bool:
        """Check if the context has expired."""
        if self.expiry is None:
            return False
        return datetime.now(timezone.utc) > self.expiry

    def has_scope(self, required_scope: TenantScope) -> bool:
        """Check if the context has at least the required scope."""
        scope_order = {TenantScope.READ: 1, TenantScope.WRITE: 2, TenantScope.ADMIN: 3}
        return scope_order.get(self.scope, 0) >= scope_order.get(required_scope, 0)
