"""
CAMEAL Confidence Decision Gate (legacy)
Kept for backward compatibility; delegates to GovernanceDecisionEngine.
"""

from typing import Dict, Any, Optional
from pathlib import Path
from .decision_engine import GovernanceDecisionEngine


class ConfidenceDecisionGate:
    def __init__(self, policy_path: Optional[Path] = None, **kwargs):
        self._engine = GovernanceDecisionEngine(policy_path)

    def evaluate(
        self,
        context: Dict[str, Any],
        confidence_result: Dict[str, Any],
        validation_report: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        return self._engine.evaluate(context, confidence_result, validation_report)
