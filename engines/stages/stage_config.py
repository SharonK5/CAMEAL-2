from dataclasses import dataclass, field
from typing import Dict, Any


@dataclass
class StageConfig:
    """
    Runtime configuration for a stage.
    """

    name: str

    enabled: bool = True

    timeout_seconds: int = 300

    retry_count: int = 0

    parameters: Dict[str, Any] = field(
        default_factory=dict
    )


    def get(
        self,
        key: str,
        default=None
    ):
        """
        Retrieve stage parameter.
        """

        return self.parameters.get(
            key,
            default
        )
