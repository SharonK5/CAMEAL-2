from dataclasses import dataclass, field


@dataclass(frozen=True)
class StageMetadata:

    name: str

    version: str

    description: str = ""

    category: str = ""

    owner: str = ""

    tags: tuple = ()

    risk_level: str = "LOW"

    requires_approval: bool = False

    deterministic: bool = True

    external_dependencies: tuple = ()
