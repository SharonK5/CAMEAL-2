"""
context/dependency_injection.py

Dependency injection container for the CAMEAL Context System.

This module provides a centralised way to build and wire all components
of the Context System – from validators to the engine, with optional
components like provenance store, event publisher, and repository.

Usage:
    from context.dependency_injection import build_context_engine, Config

    config = Config(
        registry_directory="/path/to/registry",
        schema_path="/path/to/schema.json",
        confidence_threshold=0.70
    )
    engine = build_context_engine(config)
    result = engine.process(raw_context)
"""

import os
import json
from dataclasses import dataclass, field
from typing import Optional, Dict, Any
from pathlib import Path

# Import all core components (will be implemented later)
from .validators.context_validator import ContextValidator
from .engine.context_engine import ContextEngine
from .gateway.validation_gateway import ValidationGateway
from .registry.context_registry import ContextRegistry  # placeholder
from .ontology.inference_executor import InferenceExecutor  # placeholder
from .provenance.provenance_store import ProvenanceStore  # placeholder
from .events.event_publisher import EventPublisher  # placeholder
from .repository.context_repository import ContextRepository  # placeholder


# =========================================================================
# Configuration
# =========================================================================

@dataclass
class Config:
    """Configuration for the Context System."""

    # --- Registry ---
    registry_directory: str = "context/registry"
    """Path to directory containing dimension registry YAMLs."""

    # --- Schema ---
    schema_path: Optional[str] = None
    """Path to JSON Schema file for context validation."""

    # --- Validators ---
    confidence_threshold: float = 0.70
    """Minimum acceptable confidence score (0-1)."""

    strict_mode: bool = True
    """If True, conflicts become errors; otherwise warnings."""

    stop_on_error: bool = True
    """If True, pipeline stops at first ERROR/CRITICAL issue."""

    # --- Inference (Enrichment) ---
    ontology_path: Optional[str] = None
    """Path to the ontology directory (for inference rules)."""

    enable_inference: bool = True
    """Whether to run the inference executor during enrichment."""

    # --- Provenance ---
    provenance_db_url: Optional[str] = None
    """Database URL for provenance store (e.g., sqlite:///provenance.db)."""

    # --- Events ---
    event_broker_url: Optional[str] = None
    """Broker URL for event publishing (e.g., amqp://guest:guest@localhost:5672/)."""

    # --- Repository ---
    repository_db_url: Optional[str] = None
    """Database URL for storing validated contexts."""

    # --- Versioning ---
    current_registry_version: str = "1.0.0"
    current_schema_version: str = "1.0.0"
    current_ontology_version: str = "1.0.0"
    minimum_supported_version: str = "1.0.0"

    # --- Additional overrides ---
    extra: Dict[str, Any] = field(default_factory=dict)
    """Additional arbitrary config values for specific validators."""

    @classmethod
    def from_env(cls) -> "Config":
        """Load configuration from environment variables."""
        return cls(
            registry_directory=os.getenv("CTX_REGISTRY_DIR", "context/registry"),
            schema_path=os.getenv("CTX_SCHEMA_PATH"),
            confidence_threshold=float(os.getenv("CTX_CONFIDENCE_THRESHOLD", "0.70")),
            strict_mode=os.getenv("CTX_STRICT_MODE", "true").lower() == "true",
            stop_on_error=os.getenv("CTX_STOP_ON_ERROR", "true").lower() == "true",
            ontology_path=os.getenv("CTX_ONTOLOGY_PATH"),
            enable_inference=os.getenv("CTX_ENABLE_INFERENCE", "true").lower() == "true",
            provenance_db_url=os.getenv("CTX_PROVENANCE_DB_URL"),
            event_broker_url=os.getenv("CTX_EVENT_BROKER_URL"),
            repository_db_url=os.getenv("CTX_REPOSITORY_DB_URL"),
            current_registry_version=os.getenv("CTX_REGISTRY_VERSION", "1.0.0"),
            current_schema_version=os.getenv("CTX_SCHEMA_VERSION", "1.0.0"),
            current_ontology_version=os.getenv("CTX_ONTOLOGY_VERSION", "1.0.0"),
            minimum_supported_version=os.getenv("CTX_MIN_VERSION", "1.0.0"),
        )


# =========================================================================
# Component Builders
# =========================================================================

def load_schema(schema_path: Optional[str]) -> Optional[Dict[str, Any]]:
    """Load JSON schema from file."""
    if not schema_path:
        return None
    path = Path(schema_path)
    if not path.exists():
        raise FileNotFoundError(f"Schema file not found: {schema_path}")
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def build_context_validator(config: Config) -> ContextValidator:
    """Build the master ContextValidator with all configured validators."""
    schema = load_schema(config.schema_path)

    # Instantiate the ContextValidator (this also builds all sub-validators)
    return ContextValidator(
        registry_directory=config.registry_directory,
        schema=schema or {},
        confidence_threshold=config.confidence_threshold,
        strict_mode=config.strict_mode,
        stop_on_error=config.stop_on_error,
        # Additional versioning configs passed through kwargs
        current_registry_version=config.current_registry_version,
        current_schema_version=config.current_schema_version,
        current_ontology_version=config.current_ontology_version,
        minimum_supported_version=config.minimum_supported_version,
        **config.extra
    )


def build_inference_executor(config: Config) -> Optional[InferenceExecutor]:
    """Build the inference executor if enabled and ontology path provided."""
    if not config.enable_inference or not config.ontology_path:
        return None
    # Placeholder – actual implementation will load ontology and rules.
    # For now, return a dummy instance if path exists.
    path = Path(config.ontology_path)
    if not path.exists():
        return None
    # return InferenceExecutor(ontology_path=path)
    return None  # Replace with real implementation


def build_provenance_store(config: Config) -> Optional[ProvenanceStore]:
    """Build provenance store if database URL provided."""
    if not config.provenance_db_url:
        return None
    # return ProvenanceStore(db_url=config.provenance_db_url)
    return None  # Replace with real implementation


def build_event_publisher(config: Config) -> Optional[EventPublisher]:
    """Build event publisher if broker URL provided."""
    if not config.event_broker_url:
        return None
    # return EventPublisher(broker_url=config.event_broker_url)
    return None  # Replace with real implementation


def build_repository(config: Config) -> Optional[ContextRepository]:
    """Build context repository if database URL provided."""
    if not config.repository_db_url:
        return None
    # return ContextRepository(db_url=config.repository_db_url)
    return None  # Replace with real implementation


# =========================================================================
# Main Factory
# =========================================================================

def build_context_engine(config: Config) -> ContextEngine:
    """
    Build a fully-wired ContextEngine with all components.

    Args:
        config: Configuration object.

    Returns:
        ContextEngine ready for processing.
    """
    # Build the master validator
    validator = build_context_validator(config)

    # Build optional components
    inference = build_inference_executor(config)
    provenance = build_provenance_store(config)
    events = build_event_publisher(config)
    repository = build_repository(config)

    # Assemble the engine
    return ContextEngine(
        context_validator=validator,
        inference_executor=inference,
        provenance_store=provenance,
        event_publisher=events,
        repository=repository,
    )


# =========================================================================
# Convenience: default engine from environment
# =========================================================================

def default_engine() -> ContextEngine:
    """Build a ContextEngine using environment variables."""
    config = Config.from_env()
    return build_context_engine(config)
