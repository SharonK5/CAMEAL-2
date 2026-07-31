"""
CAMEAL Governance Module
"""

from .context import GovernanceContext

from .models import (
    GovernanceDecision,
    GovernanceSignals,
    ReviewTask,
)

from .confidence_gate import (
    ConfidenceDecisionGate,
)

from .review_router import (
    ReviewRouter,
)

from .policy_engine import (
    PolicyEngine,
    PolicyConfig,
)

from .decision_engine import (
    GovernanceDecisionEngine,
)

from .exceptions import (
    GovernanceError,
    PolicyError,
    InvalidPolicyError,
    PolicySchemaError,
    PolicyIntegrityError,
    PolicyConflictError,
    PolicyVersionError,
    ApprovalError,
    InsufficientApprovalError,
    VotingConflictError,
    UnauthorizedApproverError,
    ApprovalTimeoutError,
    GovernanceDeadlockError,
    DecisionError,
    ConfidenceEvaluationError,
    LifecycleViolationError,
    UnauthorizedDecisionError,
    ReviewRoutingError,
    ReviewAssignmentError,
    InvalidAdjudicationError,
    ReviewEscalationError,
    GovernanceSecurityError,
    PolicyTamperingError,
    ProvenanceViolationError,
    SignatureVerificationError,
    AccessControlViolationError,
    AIGovernanceError,
    ModelGovernanceError,
    ModelApprovalRequiredError,
    ExplainabilityError,
    ModelDriftViolationError,
    AuditError,
    AuditTrailMissingError,
    ComplianceViolationError,
    EvidenceIntegrityError,
)


__all__ = [
    "GovernanceContext",

    "GovernanceDecision",
    "GovernanceSignals",
    "ReviewTask",

    "ConfidenceDecisionGate",
    "ReviewRouter",

    "PolicyEngine",
    "PolicyConfig",

    "GovernanceDecisionEngine",

    # Exceptions
    "GovernanceError",
    "PolicyError",
    "InvalidPolicyError",
    "PolicySchemaError",
    "PolicyIntegrityError",
    "PolicyConflictError",
    "PolicyVersionError",
    "ApprovalError",
    "InsufficientApprovalError",
    "VotingConflictError",
    "UnauthorizedApproverError",
    "ApprovalTimeoutError",
    "GovernanceDeadlockError",
    "DecisionError",
    "ConfidenceEvaluationError",
    "LifecycleViolationError",
    "UnauthorizedDecisionError",
    "ReviewRoutingError",
    "ReviewAssignmentError",
    "InvalidAdjudicationError",
    "ReviewEscalationError",
    "GovernanceSecurityError",
    "PolicyTamperingError",
    "ProvenanceViolationError",
    "SignatureVerificationError",
    "AccessControlViolationError",
    "AIGovernanceError",
    "ModelGovernanceError",
    "ModelApprovalRequiredError",
    "ExplainabilityError",
    "ModelDriftViolationError",
    "AuditError",
    "AuditTrailMissingError",
    "ComplianceViolationError",
    "EvidenceIntegrityError",
]
