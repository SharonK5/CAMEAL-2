"""
CAMEAL Escalation Trigger Framework.

This package contains trigger implementations responsible for detecting
conditions that require escalation to the Human Control layer.

Triggers only detect escalation conditions and emit standardized
EscalationEvents. They do not determine severity, assign reviewers,
or execute workflows.
"""

from .base_trigger import BaseTrigger
from .trigger_registry import TriggerRegistry

from .confidence_trigger import ConfidenceTrigger
from .risk_trigger import RiskTrigger
from .quality_trigger import QualityTrigger
from .conflict_trigger import ConflictTrigger
from .drift_trigger import DriftTrigger
from .security_trigger import SecurityTrigger
from .policy_trigger import PolicyTrigger
from .composite_trigger import CompositeTrigger

__all__ = [
    "BaseTrigger",
    "TriggerRegistry",
    "ConfidenceTrigger",
    "RiskTrigger",
    "QualityTrigger",
    "ConflictTrigger",
    "DriftTrigger",
    "SecurityTrigger",
    "PolicyTrigger",
    "CompositeTrigger",
]
