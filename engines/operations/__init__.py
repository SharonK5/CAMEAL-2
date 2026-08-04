"""
CAMEAL Dynamic Execution Engine Operations.

This package defines executable operation descriptors.

Operations define:
- operation identity
- workflow mapping
- metadata

Execution is handled by the DynamicExecutionEngine.
"""

from .operation_descriptor import OperationDescriptor

from .construct_context import CONSTRUCT_CONTEXT
from .infer_context import INFER_CONTEXT
from .govern_context import GOVERN_CONTEXT
from .validate_context import VALIDATE_CONTEXT
from .explain_context import EXPLAIN_CONTEXT
from .assess_context import ASSESS_CONTEXT
from .learn_context import LEARN_CONTEXT


__all__ = [
    "OperationDescriptor",

    "CONSTRUCT_CONTEXT",
    "INFER_CONTEXT",
    "GOVERN_CONTEXT",
    "VALIDATE_CONTEXT",
    "EXPLAIN_CONTEXT",
    "ASSESS_CONTEXT",
    "LEARN_CONTEXT",
]
