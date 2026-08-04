"""
CAMEAL Intelligence Layer.

Provides cognitive services:
- intent detection
- query understanding
- planning
- routing
"""

from .intent.intent_detector import IntentDetector

__all__ = [
    "IntentDetector",
]
