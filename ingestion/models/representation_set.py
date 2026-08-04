"""
Collection of document representations.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from .representation import Representation


@dataclass(slots=True)
class RepresentationSet:

    representations: list[Representation] = field(
        default_factory=list
    )

    def add(
        self,
        representation: Representation,
    ):

        self.representations.append(
            representation
        )

    def find(
        self,
        representation_type: str,
    ):

        for representation in self.representations:

            if (
                representation.representation_type
                == representation_type
            ):
                return representation

        return None

    def remove(
        self,
        representation_type: str,
    ):

        self.representations = [

            representation

            for representation

            in self.representations

            if (
                representation.representation_type
                != representation_type
            )
        ]

    def __iter__(self):

        return iter(
            self.representations
        )

    def __len__(self):

        return len(
            self.representations
        )
