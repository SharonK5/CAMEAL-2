"""
Security and access-control ontology.
"""

from enum import Enum


class SecurityClassification(str, Enum):

    PUBLIC = "public"

    INTERNAL = "internal"

    CONFIDENTIAL = "confidential"

    RESTRICTED = "restricted"



class AccessLevel(str, Enum):

    READ = "read"

    WRITE = "write"

    ADMIN = "admin"

    OWNER = "owner"



class SecurityEvent(str, Enum):

    AUTHENTICATION = "authentication"

    AUTHORIZATION = "authorization"

    ACCESS_GRANTED = "access_granted"

    ACCESS_DENIED = "access_denied"

    POLICY_VIOLATION = "policy_violation"



class EncryptionType(str, Enum):

    NONE = "none"

    SYMMETRIC = "symmetric"

    ASYMMETRIC = "asymmetric"
