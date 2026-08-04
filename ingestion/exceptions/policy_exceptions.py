# ingestion/exceptions/policy_exceptions.py
class PolicyError(Exception):
    """Base policy exception."""
    pass

class PolicyNotFoundError(PolicyError):
    """Raised when a required policy is missing."""
    pass

class PolicyValidationError(PolicyError):
    """Raised when policy data fails schema validation."""
    pass

class PolicyLoadError(PolicyError):
    """Raised when policy loading fails due to YAML or other errors."""
    pass
