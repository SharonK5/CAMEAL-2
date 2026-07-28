"""
Rules Loader – loads constitutional epistemic rules.

PLANE 0 FOUNDATION

Responsibilities:
- Load epistemic governance rules from YAML
- Validate rule structure
- Provide immutable access to rules
- Prevent duplicated hardcoded policy

Source of truth:
constitution/epistemic_rules.yaml
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, List, Optional
import yaml


# ============================================================
# EXCEPTIONS
# ============================================================

class EpistemicRulesError(Exception):
    """Base exception for epistemic rule failures."""


class InvalidRulesSchemaError(EpistemicRulesError):
    """Raised when YAML structure is invalid."""



# ============================================================
# RULE MODEL
# ============================================================

@dataclass(frozen=True)
class EpistemicRules:

    states: Dict[str, Any]

    transitions: Dict[str, List[str]]

    confidence_ranges: Dict[str, Dict[str, float]]

    evidence_requirements: Dict[str, List[str]]

    metadata: Dict[str, Any]



# ============================================================
# RULE LOADER
# ============================================================

class EpistemicRulesLoader:
    """
    Loads and validates constitutional epistemic rules.
    """


    REQUIRED_SECTIONS = {

        "states",

        "transitions",

        "confidence_ranges",

        "evidence_requirements",

    }


    def __init__(
        self,
        path: str | Path
    ):

        self.path = Path(path)

        self._rules: Optional[
            EpistemicRules
        ] = None



    # --------------------------------------------------------
    # LOAD
    # --------------------------------------------------------

    def load(self) -> EpistemicRules:

        if not self.path.exists():

            raise EpistemicRulesError(
                f"Rules file not found: {self.path}"
            )


        with self.path.open(
            "r",
            encoding="utf-8"
        ) as file:

            data = yaml.safe_load(file)


        self._validate_schema(
            data
        )


        self._rules = EpistemicRules(

            states=data["states"],

            transitions=data["transitions"],

            confidence_ranges=data[
                "confidence_ranges"
            ],

            evidence_requirements=data[
                "evidence_requirements"
            ],

            metadata=data.get(
                "metadata",
                {}
            )
        )


        return self._rules



    # --------------------------------------------------------
    # ACCESS
    # --------------------------------------------------------

    @property
    def rules(self) -> EpistemicRules:

        if self._rules is None:

            raise EpistemicRulesError(
                "Rules not loaded. Call load() first."
            )

        return self._rules



    # --------------------------------------------------------
    # VALIDATION
    # --------------------------------------------------------

    def _validate_schema(
        self,
        data: Dict[str, Any]
    ):

        if not isinstance(
            data,
            dict
        ):

            raise InvalidRulesSchemaError(
                "Root YAML must be a dictionary"
            )


        missing = (
            self.REQUIRED_SECTIONS
            -
            set(data.keys())
        )


        if missing:

            raise InvalidRulesSchemaError(
                f"Missing rule sections: {missing}"
            )



    # --------------------------------------------------------
    # HELPERS
    # --------------------------------------------------------

    def get_allowed_transitions(
        self,
        state: str
    ) -> List[str]:

        return self.rules.transitions.get(
            state,
            []
        )



    def get_confidence_range(
        self,
        state: str
    ) -> tuple[float, float]:

        rule = self.rules.confidence_ranges.get(
            state
        )


        if not rule:

            raise EpistemicRulesError(
                f"No confidence rule for {state}"
            )


        return (
            rule["min"],
            rule["max"]
        )



    def get_evidence_requirements(
        self,
        state: str
    ) -> List[str]:

        return self.rules.evidence_requirements.get(
            state,
            []
        )



# ============================================================
# DEFAULT FACTORY
# ============================================================

def load_epistemic_rules(
    path: str = "constitution/epistemic_rules.yaml"
) -> EpistemicRules:

    loader = EpistemicRulesLoader(
        path
    )

    return loader.load()
