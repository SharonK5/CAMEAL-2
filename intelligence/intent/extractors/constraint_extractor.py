"""
Request constraint extraction.
"""

from dataclasses import dataclass, field


@dataclass
class Constraints:

    requirements: list[str] = field(
        default_factory=list
    )

    restrictions: list[str] = field(
        default_factory=list
    )



class ConstraintExtractor:


    def extract(
        self,
        text: str,
    ) -> Constraints:

        constraints = Constraints()


        lowered = text.lower()


        if "latest" in lowered:

            constraints.requirements.append(
                "recent_sources"
            )


        if "official" in lowered:

            constraints.requirements.append(
                "authoritative_sources"
            )


        if "compare" in lowered:

            constraints.requirements.append(
                "comparison"
            )


        return constraints
