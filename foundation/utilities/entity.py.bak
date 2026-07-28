"""
CAMEAL Foundation Entity

The primitive identity boundary for all governed objects.

Capabilities:
- immutable identity
- namespace isolation
- tenancy awareness
- lifecycle tracking
- epistemic awareness
- versioning
- audit timestamps
"""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Optional
from uuid import UUID, uuid4


from ..lifecycle.state_machine import LifecycleState
from ..epistemic_state.epistemic_state import EpistemicState


class Entity:
    """
    Base class for all CAMEAL entities.

    Identity is immutable.
    State transitions are governed.
    """


    def __init__(
        self,
        namespace: str,
        entity_id: Optional[UUID] = None,
        tenant_id: Optional[str] = None,
        lifecycle_state: LifecycleState =
            LifecycleState.DRAFT,
        epistemic_state: EpistemicState =
            EpistemicState.UNKNOWN,
        created_at: Optional[datetime] = None,
    ):


        # -----------------------------
        # Identity
        # -----------------------------

        self._id = entity_id or uuid4()

        self._namespace = namespace


        # -----------------------------
        # Governance Scope
        # -----------------------------

        self._tenant_id = tenant_id


        # -----------------------------
        # Knowledge Governance
        # -----------------------------

        self._lifecycle_state = lifecycle_state

        self._epistemic_state = epistemic_state


        # -----------------------------
        # Versioning
        # -----------------------------

        self._version = 1


        # -----------------------------
        # Audit
        # -----------------------------

        now = created_at or datetime.now(
            timezone.utc
        )

        self._created_at = now

        self._updated_at = now



    # =====================================================
    # IDENTITY
    # =====================================================

    @property
    def id(self) -> UUID:

        return self._id



    @property
    def namespace(self) -> str:

        return self._namespace



    # =====================================================
    # TENANCY
    # =====================================================

    @property
    def tenant_id(self):

        return self._tenant_id



    # =====================================================
    # GOVERNANCE STATE
    # =====================================================

    @property
    def lifecycle_state(self):

        return self._lifecycle_state



    @property
    def epistemic_state(self):

        return self._epistemic_state



    @property
    def version(self):

        return self._version



    # =====================================================
    # CONTROLLED MUTATION
    # =====================================================

    def touch(self):

        self._updated_at = datetime.now(
            timezone.utc
        )

        self._version += 1



    def update_lifecycle(
        self,
        new_state: LifecycleState
    ):

        self._lifecycle_state = new_state

        self.touch()



    def update_epistemic_state(
        self,
        state: EpistemicState
    ):

        self._epistemic_state = state

        self.touch()



    # =====================================================
    # AUDIT
    # =====================================================

    @property
    def created_at(self):

        return self._created_at



    @property
    def updated_at(self):

        return self._updated_at



    # =====================================================
    # IDENTITY COMPARISON
    # =====================================================

    def __eq__(self, other):

        if not isinstance(other, Entity):

            return False

        return (
            self.id == other.id
            and
            self.namespace == other.namespace
        )



    def __hash__(self):

        return hash(
            (
                self.id,
                self.namespace
            )
        )



    def __repr__(self):

        return (
            f"{self.__class__.__name__}("
            f"id={self.id}, "
            f"namespace={self.namespace}, "
            f"state={self.lifecycle_state})"
        )
