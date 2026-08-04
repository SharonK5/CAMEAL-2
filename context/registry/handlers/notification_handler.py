"""
notification_handler.py

CAMEAL Registry Notification Handler

Responsibilities
----------------
- Listen to registry events
- Determine notification requirements
- Create notification payloads
- Route notifications through Notification Service

Does NOT:
- Send emails directly
- Manage users
- Store notifications
- Handle escalation workflows
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, Optional

from context.registry.events import (
    RegistryEvent,
    RegistryEventType,
    EventSeverity,
)


# ============================================================
# Notification Models
# ============================================================


@dataclass
class NotificationRequest:
    """
    Internal notification request.
    """

    channel: str

    title: str

    message: str

    severity: str

    metadata: Dict[str, Any]


# ============================================================
# Notification Handler
# ============================================================


class RegistryNotificationHandler:
    """
    Converts registry events into notifications.
    """

    HIGH_PRIORITY_EVENTS = {

        RegistryEventType.VALIDATION_FAILED,

        RegistryEventType.SCHEMA_INVALID,

        RegistryEventType.HIERARCHY_INVALID,

        RegistryEventType.VERSION_CONFLICT,

        RegistryEventType.MIGRATION_FAILED,

        RegistryEventType.POLICY_VIOLATION,

    }


    WARNING_EVENTS = {

        RegistryEventType.ENTRY_NOT_FOUND,

        RegistryEventType.ENTRY_AMBIGUOUS,

    }


    def __init__(
        self,
        notification_service,
    ):

        self.notification_service = (
            notification_service
        )


    # --------------------------------------------------------

    def handle(
        self,
        event: RegistryEvent,
    ):

        request = self._create_notification(
            event
        )

        if request is None:
            return None

        return self.notification_service.send(
            request
        )


    # --------------------------------------------------------

    def _create_notification(
        self,
        event: RegistryEvent,
    ) -> Optional[NotificationRequest]:


        severity = (
            event.severity.value
        )


        if event.event_type in (
            self.HIGH_PRIORITY_EVENTS
        ):

            return NotificationRequest(

                channel="governance",

                title=(
                    "CAMEAL Registry Critical Event"
                ),

                message=self._format_message(
                    event
                ),

                severity="critical",

                metadata=event.to_dict(),
            )


        if event.event_type in (
            self.WARNING_EVENTS
        ):

            return NotificationRequest(

                channel="monitoring",

                title=(
                    "CAMEAL Registry Warning"
                ),

                message=self._format_message(
                    event
                ),

                severity="warning",

                metadata=event.to_dict(),
            )


        if event.event_type == (
            RegistryEventType.APPROVAL_REQUIRED
        ):

            return NotificationRequest(

                channel="hitl",

                title=(
                    "Human Review Required"
                ),

                message=self._format_message(
                    event
                ),

                severity="warning",

                metadata=event.to_dict(),
            )


        # Informational events are usually
        # captured by audit only.

        return None


    # --------------------------------------------------------

    def _format_message(
        self,
        event: RegistryEvent,
    ) -> str:

        parts = [

            f"Registry event: "
            f"{event.event_type.value}"

        ]


        if event.dimension:

            parts.append(
                f"Dimension: {event.dimension}"
            )


        if event.entity:

            parts.append(
                f"Entity: {event.entity}"
            )


        if event.metadata:

            parts.append(
                f"Details: {event.metadata}"
            )


        return "\n".join(parts)
