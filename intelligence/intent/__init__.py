"""
Intent Understanding Module.

Responsible for identifying:
- user objective
- domain
- required workflow
- execution requirements
"""

from .intent_detector import IntentDetector
from .intent_schema import IntentResult

__all__ = [
    "IntentDetector",
    "IntentResult",
]
