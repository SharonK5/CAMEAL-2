"""
CAMEAL Execution Engine
=======================

Runtime execution kernel for the CAMEAL platform.

The engine is responsible for transforming high-level operations into
governed execution plans and coordinating stage execution.

Execution Flow
--------------
API Request
    │
    ▼
OperationRegistry
    │
    ▼
OperationResolver
    │
    ▼
WorkflowLoader
    │
    ▼
PipelineBuilder
    │
    ▼
ExecutionPlan
    │
    ▼
Dispatcher
    │
    ▼
ExecutionResult

This package contains only runtime orchestration components.
Business logic belongs in the Context, Governance, Inference,
Evidence, and other domain packages.
"""

from .dynamic_execution_engine import DynamicExecutionEngine

from .execution_context import ExecutionContext
from .execution_plan import ExecutionPlan
from .execution_result import ExecutionResult
from .execution_state import ExecutionState

from .dispatcher import Dispatcher
from .pipeline_builder import PipelineBuilder
from .dependency_resolver import DependencyResolver
from .operation_resolver import OperationResolver

from .transaction_manager import TransactionManager
from .event_dispatcher import EventDispatcher

from .exceptions import (
    EngineError,
    ExecutionError,
    PipelineError,
    DependencyResolutionError,
    WorkflowError,
    OperationResolutionError,
    DispatcherError,
    TransactionError,
)

__all__ = [
    # Runtime kernel
    "DynamicExecutionEngine",

    # Execution contracts
    "ExecutionContext",
    "ExecutionPlan",
    "ExecutionResult",
    "ExecutionState",

    # Runtime services
    "Dispatcher",
    "PipelineBuilder",
    "DependencyResolver",
    "OperationResolver",
    "TransactionManager",
    "EventDispatcher",

    # Exceptions
    "EngineError",
    "ExecutionError",
    "PipelineError",
    "DependencyResolutionError",
    "WorkflowError",
    "OperationResolutionError",
    "DispatcherError",
    "TransactionError",
]

__version__ = "1.0.0"
