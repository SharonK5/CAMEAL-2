"""
learning_handler.py

CAMEAL Registry Learning Handler

Consumes registry events and converts them into
learning signals for the adaptive intelligence loop.

Responsibilities
----------------
- Extract learning signals
- Detect recurring registry issues
- Store registry behavior patterns
- Generate adaptation recommendations
- Feed CAMEAL learning subsystem

Does NOT:
- Modify registry state
- Approve changes
- Override governance controls
"""

from __future__ import annotations

from collections import defaultdict
from datetime import datetime, timezone
from typing import Dict, List, Any


from context.registry.events import (
    RegistryEvent,
    RegistryEventType,
)


class RegistryLearningHandler:
    """
    Registry event consumer responsible for learning.
    """


    def __init__(
        self,
        learning_store=None,
        pattern_engine=None,
        adaptation_engine=None,
    ):

        self.learning_store = learning_store

        self.pattern_engine = (
            pattern_engine
        )

        self.adaptation_engine = (
            adaptation_engine
        )


        self.event_history = []

        self.pattern_counts = defaultdict(int)


    # --------------------------------------------------
    # Event Handler Entry Point
    # --------------------------------------------------

    def handle(
        self,
        event: RegistryEvent,
    ):

        """
        Process incoming registry event.
        """

        self.event_history.append(event)


        signal = self._extract_signal(
            event
        )


        self._store_signal(
            signal
        )


        pattern = self._detect_pattern(
            signal
        )


        if pattern:

            self._generate_learning_action(
                pattern
            )


    # --------------------------------------------------
    # Signal Extraction
    # --------------------------------------------------

    def _extract_signal(
        self,
        event: RegistryEvent,
    ) -> Dict[str, Any]:

        return {

            "event_type":
                event.event_type.value,


            "dimension":
                event.dimension,


            "entity":
                event.entity,


            "severity":
                event.severity.value,


            "timestamp":
                event.timestamp.isoformat(),


            "metadata":
                event.metadata,
        }


    # --------------------------------------------------
    # Signal Storage
    # --------------------------------------------------

    def _store_signal(
        self,
        signal,
    ):

        """
        Store learning observation.
        """

        if self.learning_store:

            self.learning_store.save(
                signal
            )


    # --------------------------------------------------
    # Pattern Detection
    # --------------------------------------------------

    def _detect_pattern(
        self,
        signal,
    ):

        """
        Detect repeated registry behaviour.
        """

        event_type = (
            signal["event_type"]
        )


        self.pattern_counts[
            event_type
        ] += 1


        count = self.pattern_counts[
            event_type
        ]


        # Example:
        # repeated validation failures

        if count >= 5:

            return {

                "pattern":
                    event_type,

                "frequency":
                    count,

                "dimension":
                    signal["dimension"],

            }


        return None


    # --------------------------------------------------
    # Learning Action
    # --------------------------------------------------

    def _generate_learning_action(
        self,
        pattern,
    ):


        recommendation = {

            "type":
                "registry_adaptation",


            "pattern":
                pattern["pattern"],


            "frequency":
                pattern["frequency"],


            "recommended_action":
                self._recommend_action(
                    pattern
                ),


            "created_at":
                datetime.now(
                    timezone.utc
                ).isoformat(),

        }


        if self.adaptation_engine:

            self.adaptation_engine.submit(
                recommendation
            )


    # --------------------------------------------------
    # Recommendation Logic
    # --------------------------------------------------

    def _recommend_action(
        self,
        pattern,
    ):


        mapping = {

            RegistryEventType.ENTRY_NOT_FOUND.value:
                "Review missing registry entries and improve ingestion normalization.",


            RegistryEventType.VALIDATION_FAILED.value:
                "Review registry constraints and update validation rules.",


            RegistryEventType.VERSION_CONFLICT.value:
                "Initiate registry migration assessment.",


            RegistryEventType.HIERARCHY_INVALID.value:
                "Review parent-child relationships.",

        }


        return mapping.get(
            pattern["pattern"],
            "Investigate recurring registry behaviour."
        )
