"""
query_models.py
"""

from dataclasses import dataclass
from typing import Optional, Dict, Any


@dataclass
class RegistryQueryRequest:

    dimension: str

    text: Optional[str] = None

    filters: Optional[Dict[str, Any]] = None

    mode: str = "auto"

    limit: int = 10
