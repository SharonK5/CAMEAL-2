"""
Runtime component registration.

Composition root for executable runtime components.

Responsibilities:
- delegate component registration
- populate owned registries

Does NOT:
- create registries
- own lifecycle
- execute pipelines
"""


from ingestion.runtime.registration.stages import register_stages
from ingestion.runtime.registration.workflows import register_workflows
from ingestion.runtime.registration.operations import register_operations
from ingestion.runtime.registration.providers import register_providers
from ingestion.runtime.registration.parsers import register_parsers
from ingestion.runtime.registration.validators import register_validators


def register_runtime_components(runtime):
    """
    Register executable runtime components.
    """

    register_stages(
        runtime.stage
    )

    register_workflows(
        runtime.workflow
    )

    register_operations(
        runtime.operation
    )

    register_providers(
        runtime.provider
    )

    register_parsers(
        runtime.parser
    )

    register_validators(
        runtime.validator
    )
