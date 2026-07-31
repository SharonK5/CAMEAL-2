"""
CAMEAL Governance Decision Engine

Orchestrates policy evaluation, confidence, validation, and review routing.
"""

from typing import Dict, Any, Optional
from datetime import datetime, timezone
from pathlib import Path

from .models import GovernanceSignals
from .policy_engine import PolicyEngine
from .review_router import ReviewRouter


class GovernanceDecisionEngine:
    def __init__(self, policy_path: Optional[Path] = None):
        self.policy = PolicyEngine(policy_path)
        self.router = ReviewRouter()

    def evaluate(
        self,
        context: Dict[str, Any],
        confidence_result: Dict[str, Any],
        validation_report: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        if not self.policy.config.enabled:
            return {"decision": "AUTONOMOUS", "reason": "Policy disabled"}

        thresholds = self.policy.get_thresholds()
        lifecycle_rules = self.policy.get_allowed_lifecycle()

        signals = GovernanceSignals(
            confidence_score=confidence_result.get("overall", 0.0),
            confidence_status=confidence_result.get("status", "UNKNOWN"),
            lifecycle_stage=context.get("context_stage", "unknown"),
            validation_status=validation_report.get("status") if validation_report else "UNKNOWN",
            conflicts=bool(context.get("_conflicts")),
        )

        score = signals.confidence_score
        stage = signals.lifecycle_stage
        val_status = signals.validation_status

        if val_status in ("FAILED", "BLOCKED"):
            decision = "BLOCKED"
            reason = "Validation failed"
        elif score < thresholds["blocked"]:
            decision = "BLOCKED"
            reason = f"Confidence {score} below {thresholds['blocked']}"
        elif score >= thresholds["autonomous"] and stage in lifecycle_rules["autonomous_allowed"]:
            decision = "AUTONOMOUS"
            reason = f"Confidence {score} >= {thresholds['autonomous']} and stage {stage} allowed"
        elif score >= thresholds["review"] and stage in lifecycle_rules["review_allowed"]:
            decision = "REVIEW_RECOMMENDED"
            reason = f"Confidence {score} in review band"
        else:
            decision = "BLOCKED"
            reason = "No policy rule matched"

        response = {
            "decision": decision,
            "reason": reason,
            "confidence": signals.confidence_score,
            "context_id": context.get("context_id", "unknown"),
            "signals": {
                "confidence_score": signals.confidence_score,
                "confidence_status": signals.confidence_status,
                "lifecycle_stage": signals.lifecycle_stage,
                "validation_status": signals.validation_status,
                "conflicts": signals.conflicts,
            },
            "policy": {
                "policy_id": self.policy.config.policy_id,
                "version": self.policy.config.version,
                "name": self.policy.config.name,
            },
            "provenance": {
                "decided_by": self.__class__.__name__,
                "timestamp": datetime.now(timezone.utc).isoformat(),
                "thresholds": thresholds,
                "lifecycle_rules": lifecycle_rules,
                "matched_reason": reason,
            },
            "actions": self.policy.get_actions(decision),
        }

        if decision == "REVIEW_RECOMMENDED":
            review_task = self.router.submit(
                context=context,
                decision=response,
                validation_report=validation_report,
            )
            response["review_task"] = review_task.to_dict()

        return response
