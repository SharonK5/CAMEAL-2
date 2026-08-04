"""
Runtime execution enumerations.
"""

from enum import Enum


class RuntimeEnvironment(str, Enum):

    DEVELOPMENT = "development"

    TESTING = "testing"

    STAGING = "staging"

    PRODUCTION = "production"



class RuntimeMode(str, Enum):

    LOCAL = "local"

    DISTRIBUTED = "distributed"

    EDGE = "edge"

    CLOUD = "cloud"



class ServiceStatus(str, Enum):

    STARTING = "starting"

    READY = "ready"

    DEGRADED = "degraded"

    STOPPING = "stopping"

    STOPPED = "stopped"

    FAILED = "failed"
