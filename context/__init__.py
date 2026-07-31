"""
CAMEAL Context Package
"""
# Providers
from .providers.context_provider import ContextProvider
from .providers.cached_context_provider import CachedContextProvider
from .providers.yaml_context_provider import YamlContextProvider
from .providers.context_loader import ContextLoader
from .providers.context_resolver import ContextResolver

# Registry & Ontology
from .registry.registry_service import RegistryService
from .ontology.ontology_service import ContextOntologyService
from .context_registry import ContextRegistry, ReadOnlyContextRegistry

# Manager (governance context)
from .manager import (
    ContextManager,
    ContextBuilder,
    ContextMerger,
    ContextResolver as ManagerResolver,
    ContextLifecycle,
    ContextLifecycleState,
    ContextSnapshot,
    ContextFactory,
    ContextService,
)

# Validators
from .validators.context_validator import ContextValidator
from .validators.spatial_validator import SpatialValidator

# Infrastructure
from .infrastructure.cache.context_cache import ContextCache

# Engine (runtime context)
from .engine.execution_context_validator import ExecutionContextValidator
from .engine.context_builder import ContextBuilder as ExecutionContextBuilder
from .engine.execution_context import ExecutionContext
from .engine.request_context import RequestContext
from .engine.security_context import SecurityContext
from .engine.workflow_context import WorkflowContext
from .engine.trace_context import TraceContext
from .engine.provenance_context import ProvenanceContext
from .engine.validation import ContextValidator as RuntimeContextValidator
from .engine.governance_builder import GovernanceBuilder
from .engine.stages import ContextStage, InvalidContextTransition

# Inference & Confidence
from .inference import InferenceTrace
from .confidence import ContextConfidenceAggregator

# Governance
from .governance import GovernanceContext, ConfidenceDecisionGate, GovernanceDecision

# Exceptions
from .exceptions.exceptions import (
    ContextError,
    ContextValidationError,
    ContextBuilderError,
    ContextNotFoundError,
    ContextRegistryError,
)

# Version
from .versioning.version import __version__, VERSION

__all__ = [
    # Providers
    "ContextProvider",
    "CachedContextProvider",
    "YamlContextProvider",
    "ContextLoader",
    "ContextResolver",
    # Registry & Ontology
    "RegistryService",
    "ContextOntologyService",
    "ContextRegistry",
    "ReadOnlyContextRegistry",
    # Manager
    "ContextManager",
    "ContextBuilder",
    "ContextMerger",
    "ManagerResolver",
    "ContextLifecycle",
    "ContextLifecycleState",
    "ContextSnapshot",
    "ContextFactory",
    "ContextService",
    # Validators
    "ContextValidator",
    "SpatialValidator",
    # Infrastructure
    "ContextCache",
    # Engine (runtime)
    "ExecutionContextValidator",
    "ExecutionContextBuilder",
    "ExecutionContext",
    "RequestContext",
    "SecurityContext",
    "WorkflowContext",
    "TraceContext",
    "ProvenanceContext",
    "RuntimeContextValidator",
    "GovernanceBuilder",
    "ContextStage",
    "InvalidContextTransition",
    # Inference & Confidence
    "InferenceTrace",
    "ContextConfidenceAggregator",
    # Governance
    "GovernanceContext",
    "ConfidenceDecisionGate",
    "GovernanceDecision",
    # Exceptions
    "ContextError",
    "ContextValidationError",
    "ContextBuilderError",
    "ContextNotFoundError",
    "ContextRegistryError",
    # Version
    "__version__",
    "VERSION",
]
