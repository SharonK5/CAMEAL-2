"""
cache_handler.py

CAMEAL Registry Cache Event Handler

Maintains registry cache consistency by responding
to registry lifecycle events.

Responsibilities
----------------
✓ Refresh cache
✓ Invalidate stale entries
✓ Update changed entries
✓ Handle registry reloads
✓ Handle version conflicts
"""

from __future__ import annotations

from typing import Any

from context.registry.events import (
    RegistryEvent,
    RegistryEventType,
)


class RegistryCacheHandler:
    """
    Handles registry events affecting cache state.
    """

    def __init__(self, cache):

        self.cache = cache


    # --------------------------------------------------
    # Event Router
    # --------------------------------------------------

    def handle(
        self,
        event: RegistryEvent,
    ):

        handlers = {

            RegistryEventType.REGISTRY_LOADED:
                self._registry_loaded,

            RegistryEventType.REGISTRY_REFRESHED:
                self._registry_refreshed,

            RegistryEventType.REGISTRY_RELOADED:
                self._registry_reloaded,

            RegistryEventType.ENTRY_CREATED:
                self._entry_created,

            RegistryEventType.ENTRY_UPDATED:
                self._entry_updated,

            RegistryEventType.ENTRY_DELETED:
                self._entry_deleted,

            RegistryEventType.VERSION_CONFLICT:
                self._version_conflict,
        }


        handler = handlers.get(
            event.event_type
        )


        if handler:

            return handler(event)


        return None


    # --------------------------------------------------
    # Registry Events
    # --------------------------------------------------

    def _registry_loaded(
        self,
        event: RegistryEvent,
    ):

        registry = event.metadata.get(
            "registry"
        )

        version = event.metadata.get(
            "version"
        )


        self.cache.mark_loaded(
            registry,
            version,
        )


    # --------------------------------------------------

    def _registry_refreshed(
        self,
        event: RegistryEvent,
    ):

        registry = event.metadata.get(
            "registry"
        )


        self.cache.refresh(
            registry
        )


    # --------------------------------------------------

    def _registry_reloaded(
        self,
        event: RegistryEvent,
    ):

        registry = event.metadata.get(
            "registry"
        )


        self.cache.invalidate(
            registry
        )


        self.cache.reload(
            registry
        )


    # --------------------------------------------------
    # Entry Events
    # --------------------------------------------------

    def _entry_created(
        self,
        event: RegistryEvent,
    ):

        self.cache.invalidate_index(
            event.dimension
        )


    # --------------------------------------------------

    def _entry_updated(
        self,
        event: RegistryEvent,
    ):

        dimension = event.dimension
        entity = event.entity


        self.cache.invalidate_entry(
            dimension,
            entity,
        )


        self.cache.invalidate_index(
            dimension
        )


    # --------------------------------------------------

    def _entry_deleted(
        self,
        event: RegistryEvent,
    ):

        self.cache.remove_entry(
            event.dimension,
            event.entity,
        )


    # --------------------------------------------------
    # Version Handling
    # --------------------------------------------------

    def _version_conflict(
        self,
        event: RegistryEvent,
    ):

        registry = event.metadata.get(
            "registry"
        )


        self.cache.invalidate(
            registry
        )


        self.cache.mark_stale(
            registry
        )
