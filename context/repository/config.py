"""
Repository configuration loader.
"""

import yaml
from pathlib import Path
from dataclasses import dataclass, field
from typing import Optional, Dict, Any, List


@dataclass
class BackendConfig:
    enabled: bool
    class_name: str
    kwargs: Dict[str, Any] = field(default_factory=dict)


@dataclass
class StorageConfig:
    save_current_context: bool = True
    save_snapshots: bool = True
    save_versions: bool = True
    overwrite_existing: bool = False
    auto_create_repository: bool = True


@dataclass
class VersioningConfig:
    enabled: bool = True
    strategy: str = "incremental"
    initial_version: str = "1.0.0"
    keep_history: bool = True


@dataclass
class SnapshotsConfig:
    enabled: bool = True
    immutable: bool = True
    create_on_update: bool = True
    create_on_validation: bool = True
    checksum: str = "sha256"


@dataclass
class MetadataConfig:
    record_created_at: bool = True
    record_updated_at: bool = True
    record_created_by: bool = True
    record_schema_version: bool = True
    record_registry_version: bool = True
    record_ontology_version: bool = True


@dataclass
class ProvenanceConfig:
    preserve_source: bool = True
    preserve_confidence: bool = True
    preserve_processing_history: bool = True
    preserve_lineage: bool = True


@dataclass
class CacheConfig:
    enabled: bool = True
    ttl_seconds: int = 3600
    max_entries: int = 1000


@dataclass
class LifecycleConfig:
    auto_archive: bool = True
    archive_after_days: int = 365
    soft_delete: bool = True


@dataclass
class EventsConfig:
    publish_events: bool = True
    event_types: List[str] = field(default_factory=lambda: [
        "ContextSaved", "ContextUpdated", "SnapshotCreated",
        "VersionCreated", "ContextArchived", "ContextDeleted"
    ])


@dataclass
class ValidationConfig:
    store_invalid_contexts: bool = False
    quarantine_invalid_contexts: bool = True


@dataclass
class SecurityConfig:
    encrypt_storage: bool = False
    verify_checksums: bool = True


@dataclass
class MonitoringConfig:
    collect_metrics: bool = True
    metrics: List[str] = field(default_factory=lambda: [
        "contexts_saved", "contexts_loaded", "snapshots_created",
        "versions_created", "repository_size", "cache_hits",
        "cache_misses", "storage_errors"
    ])


@dataclass
class RepositoryConfig:
    version: str = "1.0.0"
    default_backend: str = "memory"
    backends: Dict[str, BackendConfig] = field(default_factory=dict)
    storage: StorageConfig = field(default_factory=StorageConfig)
    versioning: VersioningConfig = field(default_factory=VersioningConfig)
    snapshots: SnapshotsConfig = field(default_factory=SnapshotsConfig)
    metadata: MetadataConfig = field(default_factory=MetadataConfig)
    provenance: ProvenanceConfig = field(default_factory=ProvenanceConfig)
    cache: CacheConfig = field(default_factory=CacheConfig)
    lifecycle: LifecycleConfig = field(default_factory=LifecycleConfig)
    events: EventsConfig = field(default_factory=EventsConfig)
    validation: ValidationConfig = field(default_factory=ValidationConfig)
    security: SecurityConfig = field(default_factory=SecurityConfig)
    monitoring: MonitoringConfig = field(default_factory=MonitoringConfig)

    @classmethod
    def from_yaml(cls, path: Path) -> "RepositoryConfig":
        with open(path, "r") as f:
            data = yaml.safe_load(f)
        return cls._from_dict(data)

    @classmethod
    def _from_dict(cls, data: Dict) -> "RepositoryConfig":
        cfg = data.get("repository", {})
        backends = {}
        for name, bdata in cfg.get("backends", {}).items():
            backends[name] = BackendConfig(
                enabled=bdata.get("enabled", False),
                class_name=bdata.get("class", ""),
                kwargs={k: v for k, v in bdata.items() if k not in ("enabled", "class")}
            )
        storage_data = data.get("storage", {})
        versioning_data = data.get("versioning", {})
        snapshots_data = data.get("snapshots", {})
        metadata_data = data.get("metadata", {})
        provenance_data = data.get("provenance", {})
        cache_data = data.get("cache", {})
        lifecycle_data = data.get("lifecycle", {})
        events_data = data.get("events", {})
        validation_data = data.get("validation", {})
        security_data = data.get("security", {})
        monitoring_data = data.get("monitoring", {})

        return cls(
            version=cfg.get("version", "1.0.0"),
            default_backend=cfg.get("default_backend", "memory"),
            backends=backends,
            storage=StorageConfig(**storage_data),
            versioning=VersioningConfig(**versioning_data),
            snapshots=SnapshotsConfig(**snapshots_data),
            metadata=MetadataConfig(**metadata_data),
            provenance=ProvenanceConfig(**provenance_data),
            cache=CacheConfig(**cache_data),
            lifecycle=LifecycleConfig(**lifecycle_data),
            events=EventsConfig(**events_data),
            validation=ValidationConfig(**validation_data),
            security=SecurityConfig(**security_data),
            monitoring=MonitoringConfig(**monitoring_data),
        )
