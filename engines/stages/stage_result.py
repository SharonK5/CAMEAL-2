from dataclasses import dataclass, field


@dataclass
class StageResult:

    success: bool

    output: object = None

    artifacts: dict = field(
        default_factory=dict
    )

    errors: list = field(
        default_factory=list
    )

    metadata: dict = field(
        default_factory=dict
    )
