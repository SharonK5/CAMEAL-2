"""
CAMEAL Human Assignment Subsystem

Provides human responsibility mapping for escalation workflows.

Components:
- AssignmentEngine
- RoleMapper
- ExpertiseMatcher
- WorkloadBalancer
"""

from .assignment_engine import AssignmentEngine
from .role_mapping import RoleMapper
from .expertise_matcher import ExpertiseMatcher
from .workload_balancer import WorkloadBalancer

__all__ = [
    "AssignmentEngine",
    "RoleMapper",
    "ExpertiseMatcher",
    "WorkloadBalancer",
]
