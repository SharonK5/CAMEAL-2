"""
Identity subsystem.

Provides globally unique, immutable identifiers for all governed entities.

Design principles:
- Identity is permanent.
- Namespace provides bounded context ownership.
- UUID guarantees uniqueness.
- Serialization supports persistence and APIs.
- Deterministic generation supports reproducibility.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Dict, Any, Optional
from uuid import UUID, uuid4, uuid5, NAMESPACE_URL


class IdentityError(Exception):
    """Raised when identity invariants are violated."""


@dataclass(frozen=True)
class Identity:
    """
    Globally unique identity.

    Format:

        namespace:uuid

    Example:

        climate:550e8400-e29b-41d4-a716-446655440000


    Invariants:
    - namespace must be non-empty
    - UUID must be valid
    - identity is immutable
    """

    namespace: str
    uuid: UUID
    version: str = "1.0"

    def __post_init__(self):
        namespace = self.namespace.strip().lower()

        if not namespace:
            raise IdentityError(
                "Identity namespace cannot be empty"
            )

        object.__setattr__(
            self,
            "namespace",
            namespace
        )

        if not isinstance(self.uuid, UUID):
            raise IdentityError(
                "uuid must be a UUID instance"
            )


    # ------------------------------------------------------------------
    # Constructors
    # ------------------------------------------------------------------

    @classmethod
    def generate(
        cls,
        namespace: str
    ) -> "Identity":
        """
        Generate a random globally unique identity.
        """

        return cls(
            namespace=namespace,
            uuid=uuid4()
        )


    @classmethod
    def deterministic(
        cls,
        namespace: str,
        name: str
    ) -> "Identity":
        """
        Generate deterministic identity.

        Useful for:
        - ontology concepts
        - seeded knowledge objects
        - reproducible environments
        """

        return cls(
            namespace=namespace,
            uuid=uuid5(
                NAMESPACE_URL,
                f"{namespace}:{name}"
            )
        )


    @classmethod
    def parse(
        cls,
        value: str
    ) -> "Identity":
        """
        Reconstruct identity from string.

        Example:

            climate:550e8400-e29b...
        """

        try:
            namespace, uid = value.split(":", 1)

            return cls(
                namespace=namespace,
                uuid=UUID(uid)
            )

        except Exception as exc:
            raise IdentityError(
                f"Invalid identity format: {value}"
            ) from exc


    @classmethod
    def from_dict(
        cls,
        data: Dict[str, Any]
    ) -> "Identity":

        return cls(
            namespace=data["namespace"],
            uuid=UUID(
                data["uuid"]
            ),
            version=data.get(
                "version",
                "1.0"
            )
        )


    # ------------------------------------------------------------------
    # Representation
    # ------------------------------------------------------------------

    def __str__(self) -> str:
        return (
            f"{self.namespace}:{self.uuid}"
        )


    def __repr__(self) -> str:
        return (
            "Identity("
            f"namespace='{self.namespace}', "
            f"uuid='{self.uuid}', "
            f"version='{self.version}'"
            ")"
        )


    # ------------------------------------------------------------------
    # Persistence
    # ------------------------------------------------------------------

    def to_dict(self) -> Dict[str, Any]:

        return {
            "namespace": self.namespace,
            "uuid": str(self.uuid),
            "version": self.version
        }


    def fingerprint(self) -> str:
        """
        Stable identity fingerprint.

        Useful for:
        - indexing
        - audit trails
        - graph databases
        """

        return str(self)


    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------

    def belongs_to(
        self,
        namespace: str
    ) -> bool:
        """
        Check bounded context ownership.
        """

        return (
            self.namespace ==
            namespace.strip().lower()
        )
