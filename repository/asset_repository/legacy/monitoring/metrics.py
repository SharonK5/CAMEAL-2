# repository/foundation/monitoring/metrics.py
"""
Metrics collection for repositories.
"""

from dataclasses import dataclass, field
from typing import Dict, Any


@dataclass
class RepositoryMetrics:
    """
    Metrics for a repository instance.

    Attributes:
        repository_name: Name of the repository.
        operation_count: Number of operations by type.
        error_count: Number of errors by operation.
        latency: Average latency per operation (in seconds).
        object_count: Total number of objects stored.
    """

    repository_name: str
    operation_count: Dict[str, int] = field(default_factory=dict)
    error_count: Dict[str, int] = field(default_factory=dict)
    latency: Dict[str, float] = field(default_factory=dict)
    object_count: int = 0

    def record_operation(self, operation: str) -> None:
        """Record an operation."""
        self.operation_count[operation] = self.operation_count.get(operation, 0) + 1

    def record_error(self, operation: str) -> None:
        """Record an error."""
        self.error_count[operation] = self.error_count.get(operation, 0) + 1

    def record_latency(self, operation: str, duration: float) -> None:
        """
        Record latency for an operation.

        Args:
            operation: The operation name.
            duration: Duration in seconds.
        """
        # Store the latest latency; could be extended to average.
        self.latency[operation] = duration

    def to_dict(self) -> Dict[str, Any]:
        return {
            "repository": self.repository_name,
            "operations": self.operation_count,
            "errors": self.error_count,
            "latency": self.latency,
            "objects": self.object_count,
        }

    def increment_objects(self, count: int = 1) -> None:
        """Increment the object count."""
        self.object_count += count

    def decrement_objects(self, count: int = 1) -> None:
        """Decrement the object count (minimum 0)."""
        self.object_count = max(0, self.object_count - count)
