"""
Foundation — Lifecycle Policy
Rules governing transitions.
"""
from dataclasses import dataclass, field
from typing import List

@dataclass
class LifecyclePolicy:
    """Rules governing transitions."""
    allowed_roles: List[str] = field(default_factory=list)
    require_approval: bool = False
    require_evidence: bool = False

    def is_allowed_for_role(self, role: str) -> bool:
        """Check if a role is allowed."""
        if not self.allowed_roles:
            return True
        return role in self.allowed_roles
