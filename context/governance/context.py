"""
Governance Context – metadata for governance decisions.
"""
from dataclasses import dataclass, field
from typing import Dict, Any, Optional, Tuple

@dataclass
class GovernanceContext:
    """
    Contains governance metadata for a context,
    including the five CAMEAL context dimensions.
    """
    institutional: Any = None
    jurisdictional: Any = None
    spatial: Any = None
    temporal: Any = None
    operational: Any = None
    metadata: Tuple[Tuple[str, Any], ...] = ()
    governance_id: Optional[str] = None
    policy_version: str = "1.0.0"
    extra: Dict[str, Any] = field(default_factory=dict)
