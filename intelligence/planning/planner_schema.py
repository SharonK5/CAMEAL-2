from dataclasses import dataclass, field
from typing import Dict, List, Optional


@dataclass(frozen=True)
class ExecutionStep:
    """
    Single execution unit.
    """

    name: str
    component: str
    operation: str
    dependencies: List[str] = field(default_factory=list)


@dataclass(frozen=True)
class ExecutionPlan:
    """
    Blueprint consumed by Dynamic Execution Engine.
    """

    plan_id: str

    intent: str

    workflow: str

    strategy: str

    steps: List[ExecutionStep]

    metadata: Dict = field(default_factory=dict)

    confidence: float = 0.0
