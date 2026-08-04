"""
audit_handler.py

CAMEAL Registry Audit Handler

Consumes registry events and creates immutable audit records.

Responsibilities
----------------
- Receive RegistryEvents
- Transform events into audit records
- Persist audit history
- Maintain traceability
- Support compliance reviews

Does NOT:
- enforce policies
- modify registries
- resolve conflicts
"""

from __future__ import annotations

from dataclasses import dataclass, field, asdict
from datetime import datetime, timezone
from typing import Any, Dict, Optional
from uuid import uuid4

from context.registry.events import (
    RegistryEvent,
    EventSeverity,
)


# ============================================================
# Audit Record Model
# ============================================================


@dataclass(frozen=True)
class AuditRecord:
    """
    Immutable registry audit record.
    """

    audit_id: str

    event_id: str

    event_type: str

    timestamp: datetime

    source: str

    severity: str

    dimension: Optional[str]

    entity: Optional[str]

    action: str

    metadata: Dict[str, Any] = field(
        default_factory=dict
    )


    def to_dict(self):

        record = asdict(self)

        record["timestamp"] = (
            self.timestamp.isoformat()
        )

        return record


# ============================================================
# Audit Storage Interface
# ============================================================


class AuditStore:
    """
    Abstract audit persistence interface.

    Replace with:
    - PostgreSQL
    - MongoDB
    - Elasticsearch
    - immutable ledger
    """

    def save(
        self,
        record: AuditRecord,
    ):
        raise NotImplementedError



# ============================================================
# In-Memory Audit Store
# ============================================================


class MemoryAuditStore(AuditStore):

    def __init__(self):

        self.records = []


    def save(
        self,
        record: AuditRecord,
    ):

        self.records.append(record)


    def all(self):

        return self.records



# ============================================================
# Audit Handler
# ============================================================


class RegistryAuditHandler:
    """
    Converts registry events into audit records.
    """

    def __init__(
        self,
        audit_store: AuditStore,
    ):

        self.audit_store = audit_store


    # --------------------------------------------------------

    def handle(
        self,
        event: RegistryEvent,
    ) -> AuditRecord:
        """
        Process a registry event.
        """

        record = self._create_record(event)

        self.audit_store.save(record)

        return record


    # --------------------------------------------------------

    def _create_record(
        self,
        event: RegistryEvent,
    ):

        return AuditRecord(

            audit_id=str(uuid4()),

            event_id=event.event_id,

            event_type=
            event.event_type.value,

            timestamp=
            event.timestamp,

            source=
            event.source,

            severity=
            event.severity.value,

            dimension=
            event.dimension,

            entity=
            event.entity,

            action=
            self._derive_action(event),

            metadata=
            event.metadata,
        )


    # --------------------------------------------------------

    def _derive_action(
        self,
        event: RegistryEvent,
    ) -> str:
        """
        Convert event types into audit actions.
        """

        mapping = {

            "registry.loaded":
                "LOAD_REGISTRY",

            "registry.entry.created":
                "CREATE_ENTRY",

            "registry.entry.updated":
                "UPDATE_ENTRY",

            "registry.entry.deleted":
                "DELETE_ENTRY",

            "registry.validation.failed":
                "VALIDATION_FAILURE",

            "registry.version.conflict":
                "VERSION_CONFLICT",

            "registry.load.failed":
                "LOAD_FAILURE",
        }


        return mapping.get(
            event.event_type.value,
            "UNKNOWN_ACTION",
        )
