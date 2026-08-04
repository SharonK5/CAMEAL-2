# ingestion/models/workflow.py

from __future__ import annotations

from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True, slots=True)
class WorkflowDefinition:
    """
    Declarative workflow definition.

    A workflow maps an operation onto a pipeline
    defined inside a policy document.

    Workflow definitions DO NOT contain:
    - stage ordering
    - execution logic
    - validation rules
    - runtime behaviour

    Those are resolved externally through:
        WorkflowRegistry
            |
            v
        PipelineService
            |
            v
        pipeline.yaml
    """

    name: str

    policy: str

    pipeline: str

    description: str = ""

    capability: Optional[str] = None

    version: str = "1.0"

    tags: tuple[str, ...] = ()

    validators: tuple[str, ...] = ()


    def __post_init__(self):

        if not self.name.strip():
            raise ValueError(
                "Workflow name cannot be empty"
            )

        if not self.policy.strip():
            raise ValueError(
                "Workflow policy cannot be empty"
            )

        if not self.pipeline.strip():
            raise ValueError(
                "Workflow pipeline cannot be empty"
            )


        object.__setattr__(
            self,
            "name",
            self.name.strip(),
        )

        object.__setattr__(
            self,
            "policy",
            self.policy.strip(),
        )

        object.__setattr__(
            self,
            "pipeline",
            self.pipeline.strip(),
        )


        object.__setattr__(
            self,
            "tags",
            tuple(
                t.strip().lower()
                for t in self.tags
            ),
        )


        object.__setattr__(
            self,
            "validators",
            tuple(
                v.strip().lower()
                for v in self.validators
            ),
        )



    def has_tag(
        self,
        tag: str,
    ) -> bool:

        return tag.lower() in self.tags



    def has_any_tag(
        self,
        *tags: str,
    ) -> bool:

        normalized = {
            tag.lower()
            for tag in tags
        }

        return bool(
            normalized.intersection(
                self.tags
            )
        )



    def has_all_tags(
        self,
        *tags: str,
    ) -> bool:

        normalized = {
            tag.lower()
            for tag in tags
        }

        return normalized.issubset(
            set(self.tags)
        )
