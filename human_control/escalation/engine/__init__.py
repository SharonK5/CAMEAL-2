"""
CAMEAL Escalation Engine Package

Provides decision processing components for human escalation.

The engine layer is responsible for:
- evaluating escalation rules
- calculating severity
- assigning priority levels
- managing escalation states
- generating explanations
- maintaining decision traceability

It does not:
- assign reviewers
- execute workflows
- send notifications

Those responsibilities belong to:
- assignments/
- workflows/
- queues/
"""

from .escalation_engine import EscalationEngine
from .rule_evaluator import RuleEvaluator
from .severity_calculator import SeverityCalculator
from .priority_manager import PriorityManager
from .escalation_state import EscalationState
from .explanation_builder import ExplanationBuilder
from .decision_trace import DecisionTrace


__all__ = [

    "EscalationEngine",

    "RuleEvaluator",

    "SeverityCalculator",

    "PriorityManager",

    "EscalationState",

    "ExplanationBuilder",

    "DecisionTrace",

]


__version__ = "1.0.0"
