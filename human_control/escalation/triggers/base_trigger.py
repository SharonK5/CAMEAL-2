"""
CAMEAL Base Escalation Trigger

Defines the abstract interface for all escalation triggers.

A trigger is responsible for detecting whether a specific condition
requires escalation. It does not assign severity, reviewers,
or execute workflows.

Author: CAMEAL Framework
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any, Dict, List


@dataclass(slots=True)
class EscalationEvent:
    """
    Standard event emitted by every trigger.
    """

    trigger: str

    triggered: bool

    reason: str

    evidence: List[Any] = field(default_factory=list)

    metadata: Dict[str, Any] = field(default_factory=dict)

    timestamp: datetime = field(
        default_factory=lambda: datetime.now(timezone.utc)
    )


class BaseTrigger(ABC):
    """
    Abstract base class for all escalation triggers.
    """

    @property
    @abstractmethod
    def name(self) -> str:
        """
        Unique trigger name.
        """
        raise NotImplementedError

    @property
    def enabled(self) -> bool:
        """
        Whether this trigger is active.
        """
        return True

    @abstractmethod
    def evaluate(
        self,
        context: Dict[str, Any]
    ) -> EscalationEvent:
        """
        Evaluate the supplied context.

        Parameters
        ----------
        context
            Context, evidence, or event payload.

        Returns
        -------
        EscalationEvent
        """
        raise NotImplementedError

    def supports(
        self,
        event_type: str
    ) -> bool:
        """
        Optional filter indicating whether this trigger
        supports a given event type.
        """
        return True
