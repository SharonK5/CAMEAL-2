"""
CAMEAL Governance Exceptions

Central exception hierarchy for:
- Policy lifecycle governance
- Approval workflows
- Decision controls
- Human review
- AI governance
- Security assurance
- Audit compliance
"""


class GovernanceError(Exception):
    """
    Base exception for all governance failures.
    """
    pass


# ==========================================================
# POLICY GOVERNANCE
# ==========================================================

class PolicyError(GovernanceError):
    """
    Base policy management failure.
    """
    pass


class InvalidPolicyError(PolicyError):
    """
    Policy content is malformed or violates rules.
    """
    pass


class PolicySchemaError(PolicyError):
    """
    Policy YAML does not conform to expected schema.
    """
    pass


class PolicyIntegrityError(PolicyError):
    """
    Policy checksum, signature, or integrity verification failed.
    """
    pass


class PolicyConflictError(PolicyError):
    """
    Two policies conflict in scope, priority, or authority.
    """
    pass


class PolicyVersionError(PolicyError):
    """
    Unsupported or invalid policy version transition.
    """
    pass


# ==========================================================
# APPROVAL AND VOTING GOVERNANCE
# ==========================================================

class ApprovalError(GovernanceError):
    """
    Base approval workflow failure.
    """
    pass


class InsufficientApprovalError(ApprovalError):
    """
    Required approval quorum was not reached.
    """
    pass


class VotingConflictError(ApprovalError):
    """
    Governance votes produce unresolved conflict.
    """
    pass


class UnauthorizedApproverError(ApprovalError):
    """
    Approver lacks required authority.
    """
    pass


class ApprovalTimeoutError(ApprovalError):
    """
    Approval window expired.
    """
    pass


class GovernanceDeadlockError(ApprovalError):
    """
    Decision cannot progress due to unresolved governance conflict.
    """
    pass


# ==========================================================
# DECISION GOVERNANCE
# ==========================================================

class DecisionError(GovernanceError):
    """
    Base decision engine failure.
    """
    pass


class ConfidenceEvaluationError(DecisionError):
    """
    Confidence score could not be evaluated.
    """
    pass


class LifecycleViolationError(DecisionError):
    """
    Context attempted invalid lifecycle transition.
    """
    pass


class UnauthorizedDecisionError(DecisionError):
    """
    Decision bypassed governance controls.
    """
    pass


# ==========================================================
# HUMAN REVIEW GOVERNANCE
# ==========================================================

class ReviewRoutingError(GovernanceError):
    """
    Human review routing failure.
    """
    pass


class ReviewAssignmentError(ReviewRoutingError):
    """
    Review task cannot be assigned.
    """
    pass


class InvalidAdjudicationError(ReviewRoutingError):
    """
    Human decision does not satisfy adjudication schema.
    """
    pass


class ReviewEscalationError(ReviewRoutingError):
    """
    Review escalation process failed.
    """
    pass


# ==========================================================
# SECURITY AND TRUST
# ==========================================================

class GovernanceSecurityError(GovernanceError):
    """
    Security control failure.
    """
    pass


class PolicyTamperingError(GovernanceSecurityError):
    """
    Policy modification detected without authorization.
    """
    pass


class ProvenanceViolationError(GovernanceSecurityError):
    """
    Required provenance chain missing or invalid.
    """
    pass


class SignatureVerificationError(GovernanceSecurityError):
    """
    Digital signature verification failed.
    """
    pass


class AccessControlViolationError(GovernanceSecurityError):
    """
    User/service attempted unauthorized governance action.
    """
    pass


# ==========================================================
# AI GOVERNANCE
# ==========================================================

class AIGovernanceError(GovernanceError):
    """
    Base AI governance failure.
    """
    pass


class ModelGovernanceError(AIGovernanceError):
    """
    AI model violates governance rules.
    """
    pass


class ModelApprovalRequiredError(AIGovernanceError):
    """
    Model deployment requires additional approval.
    """
    pass


class ExplainabilityError(AIGovernanceError):
    """
    Required explanation cannot be generated.
    """
    pass


class ModelDriftViolationError(AIGovernanceError):
    """
    Model performance drift exceeds governance limits.
    """
    pass


# ==========================================================
# AUDIT AND COMPLIANCE
# ==========================================================

class AuditError(GovernanceError):
    """
    Base audit failure.
    """
    pass


class AuditTrailMissingError(AuditError):
    """
    Required governance evidence is missing.
    """
    pass


class ComplianceViolationError(AuditError):
    """
    Governance action violates compliance requirements.
    """
    pass


class EvidenceIntegrityError(AuditError):
    """
    Evidence chain has integrity issues.
    """
    pass
