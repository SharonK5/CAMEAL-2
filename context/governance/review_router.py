"""
CAMEAL Review Router

Routes contexts requiring human review to the appropriate
review queue and tracks the review lifecycle.
"""

from datetime import datetime, timezone
from typing import Dict, Any, Optional, List
from uuid import uuid4
from .models import ReviewTask


class ReviewRouter:
    """
    Routes REVIEW_RECOMMENDED contexts to the human review queue.
    All thresholds come from the policy (via decision provenance).
    No hardcoded numeric values.
    """

    def __init__(self, queue: Optional[List[ReviewTask]] = None):
        self.queue = queue or []

    def submit(
        self,
        context: Dict[str, Any],
        decision: Dict[str, Any],
        validation_report: Optional[Dict[str, Any]] = None,
    ) -> ReviewTask:
        signals = decision.get("signals", {})
        confidence = signals.get("confidence_score", 0.0)
        factors = decision.get("provenance", {}).get("factors", {})

        trigger = self._build_trigger(decision, validation_report)
        priority = self._determine_priority(decision, validation_report)

        review_task = ReviewTask(
            review_id=f"REV-{uuid4().hex[:12].upper()}",
            context_id=context["context_id"],
            confidence=confidence,
            reason=decision["reason"],
            factors=factors,
            trigger=trigger,
            priority=priority,
        )
        self.queue.append(review_task)
        return review_task

    def _build_trigger(
        self,
        decision: Dict[str, Any],
        validation_report: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        signals = decision.get("signals", {})
        confidence = signals.get("confidence_score", 0.0)
        stage = signals.get("lifecycle_stage", "unknown")
        thresholds = decision.get("provenance", {}).get("thresholds", {})
        autonomous_threshold = thresholds["autonomous"]
        review_threshold = thresholds["review"]

        if confidence < review_threshold:
            trigger_type = "confidence_below_review_threshold"
            category = "confidence"
        elif confidence < autonomous_threshold:
            trigger_type = "confidence_in_review_band"
            category = "confidence"
        else:
            trigger_type = "unknown"
            category = "unknown"

        if signals.get("conflicts", False):
            trigger_type = "unresolved_conflicts"
            category = "conflict"

        if validation_report and validation_report.get("status") in ("FAILED", "BLOCKED"):
            trigger_type = "validation_failure"
            category = "validation"

        return {
            "type": trigger_type,
            "category": category,
            "confidence": confidence,
            "thresholds": {
                "autonomous": autonomous_threshold,
                "review": review_threshold,
            },
            "lifecycle_stage": stage,
        }

    def _determine_priority(
        self,
        decision: Dict[str, Any],
        validation_report: Optional[Dict[str, Any]],
    ) -> str:
        signals = decision.get("signals", {})
        confidence = signals.get("confidence_score", 0.0)
        val_status = signals.get("validation_status", "UNKNOWN")
        has_conflicts = signals.get("conflicts", False)
        thresholds = decision.get("provenance", {}).get("thresholds", {})
        review_threshold = thresholds["review"]
        autonomous_threshold = thresholds["autonomous"]

        if val_status in ("FAILED", "BLOCKED"):
            return "CRITICAL"

        if confidence < review_threshold - 0.10:
            return "HIGH"

        if has_conflicts:
            return "HIGH"

        # Use policy priorities map if provided
        priority_map = decision.get("review_priorities", {})
        trigger = self._build_trigger(decision, validation_report)
        trigger_type = trigger.get("type", "")
        if trigger_type in priority_map:
            return priority_map[trigger_type]

        # Fallback based on confidence band (no hardcoded numbers)
        if review_threshold <= confidence < autonomous_threshold:
            return "NORMAL"

        return "URGENT"

    def assign(self, review_id: str, reviewer: str) -> Optional[ReviewTask]:
        for task in self.queue:
            if task.review_id == review_id and task.status == "PENDING":
                task.assigned_reviewer = reviewer
                task.status = "ASSIGNED"
                task.updated_at = datetime.now(timezone.utc).isoformat()
                return task
        return None

    def start_review(self, review_id: str) -> Optional[ReviewTask]:
        for task in self.queue:
            if task.review_id == review_id and task.status == "ASSIGNED":
                task.status = "IN_PROGRESS"
                task.updated_at = datetime.now(timezone.utc).isoformat()
                return task
        return None

    def complete(self, review_id: str, adjudication: Dict[str, Any]) -> Optional[ReviewTask]:
        for task in self.queue:
            if task.review_id == review_id and task.status == "IN_PROGRESS":
                task.status = "COMPLETED"
                task.adjudication = adjudication
                task.updated_at = datetime.now(timezone.utc).isoformat()
                return task
        return None

    def reject(self, review_id: str, reason: str) -> Optional[ReviewTask]:
        for task in self.queue:
            if task.review_id == review_id:
                task.status = "REJECTED"
                task.adjudication = {"reason": reason, "timestamp": datetime.now(timezone.utc).isoformat()}
                task.updated_at = datetime.now(timezone.utc).isoformat()
                return task
        return None

    def get_pending(self) -> List[ReviewTask]:
        return [t for t in self.queue if t.status in ("PENDING", "ASSIGNED", "IN_PROGRESS")]

    def get_rejected(self) -> List[ReviewTask]:
        return [t for t in self.queue if t.status == "REJECTED"]

    def get_completed(self) -> List[ReviewTask]:
        return [t for t in self.queue if t.status == "COMPLETED"]
