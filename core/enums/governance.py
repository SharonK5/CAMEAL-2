"""
Governance ontology enumerations.

Contains decision and accountability concepts.
Policies and thresholds remain external.
"""

from enum import Enum



class GovernanceDomain(str, Enum):

    DATA = "data"

    AI = "ai"

    SECURITY = "security"

    PRIVACY = "privacy"

    CLIMATE = "climate"

    AGRICULTURE = "agriculture"

    HEALTH = "health"

    FINANCE = "finance"

    PUBLIC_SERVICE = "public_service"



class GovernanceAction(str, Enum):

    APPROVE = "approve"

    REVIEW = "review"

    ESCALATE = "escalate"

    REJECT = "reject"

    MONITOR = "monitor"



class GovernanceDecisionSource(str, Enum):

    RULE = "rule"

    MODEL = "model"

    HUMAN = "human"

    HYBRID = "hybrid"



class GovernanceRiskLevel(str, Enum):

    UNKNOWN = "unknown"

    LOW = "low"

    MEDIUM = "medium"

    HIGH = "high"

    CRITICAL = "critical"



class AccountabilityType(str, Enum):

    AUDIT = "audit"

    EXPLANATION = "explanation"

    APPROVAL = "approval"

    OVERSIGHT = "oversight"

    REPORTING = "reporting"
