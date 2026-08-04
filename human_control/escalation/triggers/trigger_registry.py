"""
CAMEAL Trigger Registry

Central registry for all escalation triggers.

Responsibilities:
- Register trigger implementations
- Prevent duplicate registrations
- Enable/disable triggers
- Discover triggers by category
- Support domain-specific trigger extensions

It does NOT evaluate triggers.
"""

from typing import Dict, List, Optional

from .base_trigger import BaseTrigger


class TriggerRegistry:
    """
    Registry of escalation trigger implementations.
    """

    def __init__(self):
        self._triggers: Dict[str, BaseTrigger] = {}
        self._enabled: Dict[str, bool] = {}

    # ---------------------------------------------------------
    # Registration
    # ---------------------------------------------------------

    def register(self, trigger: BaseTrigger) -> None:
        """
        Register a trigger implementation.
        """

        if trigger.name in self._triggers:
            raise ValueError(
                f"Trigger '{trigger.name}' is already registered."
            )

        self._triggers[trigger.name] = trigger
        self._enabled[trigger.name] = True

    def unregister(self, trigger_name: str) -> None:
        """
        Remove a trigger.
        """

        self._triggers.pop(trigger_name, None)
        self._enabled.pop(trigger_name, None)

    # ---------------------------------------------------------
    # Enable / Disable
    # ---------------------------------------------------------

    def enable(self, trigger_name: str) -> None:
        if trigger_name in self._enabled:
            self._enabled[trigger_name] = True

    def disable(self, trigger_name: str) -> None:
        if trigger_name in self._enabled:
            self._enabled[trigger_name] = False

    def is_enabled(self, trigger_name: str) -> bool:
        return self._enabled.get(trigger_name, False)

    # ---------------------------------------------------------
    # Lookup
    # ---------------------------------------------------------

    def get(self, trigger_name: str) -> Optional[BaseTrigger]:
        return self._triggers.get(trigger_name)

    def all(self) -> List[BaseTrigger]:
        return list(self._triggers.values())

    def enabled(self) -> List[BaseTrigger]:
        return [
            trigger
            for name, trigger in self._triggers.items()
            if self._enabled.get(name, False)
        ]

    # ---------------------------------------------------------
    # Categories
    # ---------------------------------------------------------

    def by_category(self, category: str) -> List[BaseTrigger]:
        """
        Return all enabled triggers in a category.
        """

        return [
            trigger
            for trigger in self.enabled()
            if getattr(trigger, "category", None) == category
        ]

    # ---------------------------------------------------------
    # Metadata
    # ---------------------------------------------------------

    def summary(self):

        return {
            "registered": len(self._triggers),
            "enabled": len(self.enabled()),
            "disabled": len(self._triggers) - len(self.enabled()),
            "triggers": sorted(self._triggers.keys()),
        }
