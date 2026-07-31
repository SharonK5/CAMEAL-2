"""
Retention Policy – defines how long to keep snapshots.
"""

from datetime import datetime, timedelta
from typing import Optional
from enum import Enum


class RetentionUnit(Enum):
    SECONDS = "seconds"
    MINUTES = "minutes"
    HOURS = "hours"
    DAYS = "days"
    WEEKS = "weeks"
    MONTHS = "months"
    YEARS = "years"


class RetentionPolicy:
    def __init__(self, value: int, unit: RetentionUnit, max_snapshots: Optional[int] = None):
        self.value = value
        self.unit = unit
        self.max_snapshots = max_snapshots

    def is_expired(self, snapshot_timestamp: datetime) -> bool:
        now = datetime.now()
        delta = timedelta(**{self.unit.value: self.value})
        return now - snapshot_timestamp > delta

    def should_keep(self, snapshot_index: int) -> bool:
        if self.max_snapshots is None:
            return True
        return snapshot_index < self.max_snapshots
