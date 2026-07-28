"""
CAMEAL Foundation Aggregate

A consistency boundary enforcing:
- entity ownership
- invariant protection
- optimistic concurrency
- domain events
- controlled mutation
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any, Dict, Optional, List, Callable

from .entity import Entity


# ============================================================
# DOMAIN EVENT
# ============================================================

@dataclass(frozen=True)
class AggregateEvent:

    aggregate_id: Any
    event_type: str
    payload: Dict[str, Any]

    timestamp: datetime = field(
        default_factory=lambda:
        datetime.now(timezone.utc)
    )


# ============================================================
# AGGREGATE
# ============================================================

class Aggregate:
    """
    Aggregate root consistency boundary.

    External actors interact only through root operations.
    """


    def __init__(
        self,
        root_entity: Entity,
        ownership: Dict[str, Any],
        internal_entities: Optional[List[Entity]] = None,
        invariant_checker: Optional[
            Callable[["Aggregate"], None]
        ] = None,
        event_handler: Optional[
            Callable[[AggregateEvent], None]
        ] = None
    ):

        self._root = root_entity

        self._ownership = ownership.copy()

        self._internal = list(
            internal_entities or []
        )

        self._version = 1

        self._events: List[AggregateEvent] = []

        self._invariant_checker = invariant_checker

        self._event_handler = event_handler



    # ========================================================
    # ACCESSORS
    # ========================================================

    @property
    def id(self):

        return self._root.id



    @property
    def root(self) -> Entity:

        return self._root



    @property
    def ownership(self):

        return self._ownership.copy()



    @property
    def internal_entities(self):

        return list(self._internal)



    @property
    def version(self):

        return self._version



    @property
    def events(self):

        return list(self._events)



    # ========================================================
    # GOVERNED MUTATION
    # ========================================================

    def add_internal_entity(
        self,
        entity: Entity
    ):

        if entity in self._internal:

            raise ValueError(
                f"Entity {entity.id} already exists."
            )


        self._internal.append(entity)


        self._commit(
            event_type="ENTITY_ADDED",
            payload={
                "entity_id": entity.id
            }
        )



    def remove_internal_entity(
        self,
        entity_id: Any
    ):

        before = len(
            self._internal
        )


        self._internal = [
            e for e in self._internal
            if e.id != entity_id
        ]


        if len(self._internal) < before:

            self._commit(
                event_type="ENTITY_REMOVED",
                payload={
                    "entity_id": entity_id
                }
            )



    # ========================================================
    # CONCURRENCY
    # ========================================================

    def check_version(
        self,
        expected_version: int
    ):

        if self._version != expected_version:

            raise RuntimeError(
                f"""
                Concurrency conflict.

                Expected:
                {expected_version}

                Current:
                {self._version}
                """
            )



    # ========================================================
    # COMMIT
    # ========================================================

    def _commit(
        self,
        event_type: str,
        payload: Dict[str, Any]
    ):

        self.validate_invariants()


        self._version += 1


        event = AggregateEvent(
            aggregate_id=self.id,
            event_type=event_type,
            payload=payload
        )


        self._events.append(event)


        if self._event_handler:

            self._event_handler(event)



    # ========================================================
    # CONSTITUTIONAL VALIDATION
    # ========================================================

    def validate_invariants(self):

        if self._invariant_checker:

            self._invariant_checker(self)



    def __repr__(self):

        return (
            f"Aggregate("
            f"id={self.id}, "
            f"version={self.version})"
        )
