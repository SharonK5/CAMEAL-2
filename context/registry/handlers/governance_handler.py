"""
governance_handler.py

CAMEAL Registry Governance Event Handler

Responsibilities
----------------
- Consume registry governance events
- Evaluate governance impact
- Create governance actions
- Trigger approvals
- Escalate high-risk changes
- Maintain accountability trail

The handler does NOT decide policy.
It delegates decisions to governance services.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Dict, Any, Optional

from context.registry.events import (
    RegistryEvent,
    RegistryEventType,
    EventSeverity,
)


# ============================================================
# Governance Action Model
# ============================================================


@dataclass
class GovernanceAction:

    action_type: str

    event_id: str

    priority: str

    created_at: datetime

    details: Dict[str, Any]


# ============================================================
# Governance Handler
# ============================================================


class GovernanceHandler:
    """
    Handles governance implications of registry events.
    """

    HIGH_RISK_EVENTS = {

        RegistryEventType.VERSION_CONFLICT,

        RegistryEventType.SCHEMA_INVALID,

        RegistryEventType.HIERARCHY_INVALID,

        RegistryEventType.POLICY_VIOLATION,

        RegistryEventType.MIGRATION_FAILED,
    }


    APPROVAL_REQUIRED_EVENTS = {

        RegistryEventType.ENTRY_CREATED,

        RegistryEventType.ENTRY_UPDATED,

        RegistryEventType.ENTRY_DELETED,

    }


    def __init__(
        self,
        governance_engine=None,
        approval_service=None,
        audit_store=None,
        escalation_service=None,
    ):

        self.governance_engine = governance_engine

        self.approval_service = approval_service

        self.audit_store = audit_store

        self.escalation_service = escalation_service


    # --------------------------------------------------------

    def handle(
        self,
        event: RegistryEvent,
    ) -> Optional[GovernanceAction]:

        """
        Process incoming registry event.
        """

        self._audit(event)


        if event.event_type in self.HIGH_RISK_EVENTS:

            return self._handle_high_risk(event)


        if event.event_type in self.APPROVAL_REQUIRED_EVENTS:

            return self._request_approval(event)


        return None


    # --------------------------------------------------------

    def _handle_high_risk(
        self,
        event: RegistryEvent,
    ):

        action = GovernanceAction(

            action_type=
            "ESCALATE",

            event_id=
            event.event_id,

            priority=
            "HIGH",

            created_at=
            datetime.now(timezone.utc),

            details={
                "reason":
                    event.event_type.value,

                "dimension":
                    event.dimension,

                "entity":
                    event.entity,

                "metadata":
                    event.metadata,
            }
        )


        if self.escalation_service:

            self.escalation_service.raise_case(
                action
            )


        return action


    # --------------------------------------------------------

    def _request_approval(
        self,
        event: RegistryEvent,
    ):

        action = GovernanceAction(

            action_type=
            "APPROVAL_REQUIRED",

            event_id=
            event.event_id,

            priority=
            "MEDIUM",

            created_at=
            datetime.now(timezone.utc),

            details={
                "change_type":
                    event.event_type.value,

                "dimension":
                    event.dimension,

                "entity":
                    event.entity,
            }
        )


        if self.approval_service:

            self.approval_service.submit(
                action
            )


        return action


    # --------------------------------------------------------

    def _audit(
        self,
        event: RegistryEvent,
    ):

        """
        Persist governance-relevant history.
        """

        if self.audit_store:

            self.audit_store.record(
                {
                    "event":
                        event.to_dict(),

                    "processed_by":
                        "governance_handler",

                    "timestamp":
                        datetime.now(
                            timezone.utc
                        ).isoformat()
                }
            )
