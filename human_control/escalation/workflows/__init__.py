"""
CAMEAL Human Control - Escalation Workflows

Contains human intervention process definitions:

- Review workflow
- Approval workflow
- Adjudication workflow
- Override workflow
- Closure workflow

Workflows orchestrate human decisions after
escalation has been triggered.

They do not:
- detect escalation conditions
- calculate risk/confidence
- assign reviewers
- manage queues

Those responsibilities belong to:
- triggers/
- engine/
- assignments/
- queues/
"""

from .base_workflow import BaseWorkflow

from .review_workflow import ReviewWorkflow
from .approval_workflow import ApprovalWorkflow
from .adjudication_workflow import AdjudicationWorkflow
from .override_workflow import OverrideWorkflow
from .closure_workflow import ClosureWorkflow


__all__ = [

    "BaseWorkflow",

    "ReviewWorkflow",

    "ApprovalWorkflow",

    "AdjudicationWorkflow",

    "OverrideWorkflow",

    "ClosureWorkflow",

]


__version__ = "1.0.0"
