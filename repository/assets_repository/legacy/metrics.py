# repository/monitoring/metrics.py
from dataclasses import dataclass, field
from typing import Dict, Any


@dataclass
class RepositoryMetrics:
    """Metrics for a repository instance."""

    repository_name: str
    operation_count: Dict[str, int] = field(default_factory=dict)
    error_count: Dict[str, int] = field(default_factory=dict)
    latency: Dict[str, float] = field(default_factory=dict)
    object_count: int = 0

    def record_operation(self, operation: str) -> None:
        self.operation_count[operation] = self.operation_count.get(operation, 0) + 1

    def record_error(self, operation: str) -> None:
        self.error_count[operation] = self.error_count.get(operation, 0) + 1

    def record_latency(self, operation: str, duration: float) -> None:
        self.latency[operation] = duration

    def to_dict(self) -> Dict[str, Any]:
        return {
            "repository": self.repository_name,
            "operations": self.operation_count,
            "errors": self.error_count,
            "latency": self.latency,
            "objects": self.object_count,
        }
