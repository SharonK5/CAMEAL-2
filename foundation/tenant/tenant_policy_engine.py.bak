"""
TenantPolicyEngine – enforces tenant isolation and cross-tenant authorization.
"""

from typing import Optional
from .tenant import Tenant


class TenantPolicyEngine:
    """Enforces tenant-boundary rules."""

    def __init__(self):
        self._tenants = {}

    def register_tenant(self, tenant: Tenant) -> None:
        self._tenants[tenant.tenant_id] = tenant

    def get_tenant(self, tenant_id) -> Optional[Tenant]:
        return self._tenants.get(tenant_id)

    def check_cross_tenant_access(
        self, requesting_tenant: Tenant, target_tenant: Tenant
    ) -> bool:
        """
        Determine if cross-tenant access is authorized.
        In foundation, we default to false unless explicit authorization.
        """
        # For foundation, we only allow access if same tenant
        return requesting_tenant.tenant_id == target_tenant.tenant_id

    def authorize_operation(self, tenant: Tenant, resource_tenant: Tenant) -> bool:
        """
        Check if a tenant can operate on a resource owned by another tenant.
        """
        if tenant.tenant_id == resource_tenant.tenant_id:
            return True
        # In real system, this would check policies; foundation rejects by default.
        return False
