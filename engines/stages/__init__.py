"""
CAMEAL Execution Stages Framework

Provides the base contracts and runtime
components required by executable stages.
"""

from .base_stage import BaseStage
from .stage_context import StageContext
from .stage_result import StageResult
from .stage_metadata import StageMetadata
from .stage_config import StageConfig


__all__ = [
    "BaseStage",
    "StageContext",
    "StageResult",
    "StageMetadata",
    "StageConfig",
]
