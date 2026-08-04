"""
Decision and governance enums.
"""

from enum import Enum


class DecisionType(str, Enum):

    APPROVE = "approve"

    REJECT = "reject"

    ESCALATE = "escalate"

    REVIEW = "review"



class DecisionSource(str, Enum):

    RULE = "rule"

    MODEL = "model"

    HUMAN = "human"

    HYBRID = "hybrid"



class ConfidenceLevel(str, Enum):

    LOW = "low"

    MEDIUM = "medium"

    HIGH = "high"

    VERIFIED = "verified"
