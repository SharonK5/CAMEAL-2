"""
Runtime Event Dispatcher
"""

from __future__ import annotations

from collections import defaultdict
from typing import Callable


class EventDispatcher:
    """
    Lightweight publish/subscribe dispatcher.
    """

    def __init__(self):

        self._listeners = defaultdict(list)

    def subscribe(
        self,
        event_name: str,
        callback: Callable,
    ):

        self._listeners[event_name].append(
            callback
        )

    def unsubscribe(
        self,
        event_name: str,
        callback: Callable,
    ):

        if callback in self._listeners[event_name]:

            self._listeners[event_name].remove(
                callback
            )

    def publish(
        self,
        event_name: str,
        payload=None,
    ):

        for callback in self._listeners.get(
            event_name,
            [],
        ):

            callback(payload)
