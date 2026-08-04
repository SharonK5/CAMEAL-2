"""
CAMEAL Context Inference Engine

Responsible for deriving implicit context relationships
from explicit context, ontology, mappings, and rules.

This module does NOT generate knowledge.
It infers missing context required for contextualization.
"""

from datetime import datetime, timezone
from typing import Dict, List, Any, Optional


class ContextInferenceEngine:
    """
    Infers missing context dimensions.

    Inputs:
        - Explicit context
        - Ontology relationships
        - Context inference rules

    Outputs:
        - Inferred context
        - Reasoning trace
        - Confidence scores
    """


    def __init__(
        self,
        ontology=None,
        rules=None,
        confidence_engine=None
    ):
        self.ontology = ontology
        self.rules = rules or []
        self.confidence_engine = confidence_engine


    def infer(
        self,
        context: Dict[str, Any],
        metadata: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """
        Main inference entry point.
        """

        inferred = {}

        traces = []


        results = [
            self._infer_spatial(context),
            self._infer_jurisdiction(context),
            self._infer_institutional(context),
            self._infer_environmental(context),
            self._apply_rules(context, metadata)
        ]


        for result in results:
            if result:
                inferred.update(result)


        return {
            "explicit_context": context,
            "inferred_context": inferred,
            "reasoning_trace": traces,
            "timestamp": datetime.now(timezone.utc).isoformat()
        }



    def _infer_spatial(
        self,
        context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        Infer geographic hierarchy.

        Example:

        county:
            Kakamega

        implies:

        country:
            Kenya
        """

        spatial = context.get("spatial", {})

        if not spatial:
            return {}


        inferred = {}


        county = spatial.get("county")


        if county and self.ontology:

            parent = self.ontology.get_parent(
                entity=county,
                relationship="located_in"
            )

            if parent:
                inferred["spatial"] = {
                    "country": parent
                }


        return inferred



    def _infer_jurisdiction(
        self,
        context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        Infer administrative authority.

        Example:

        county:
            Kakamega

        implies:

        authority:
            County Government of Kakamega
        """

        spatial = context.get("spatial", {})

        county = spatial.get("county")


        if not county:
            return {}


        return {
            "jurisdictional": {
                "administrative_authority":
                    f"County Government of {county}"
            }
        }



    def _infer_institutional(
        self,
        context: Dict[str, Any]
    ) -> Dict[str, Any]:

        institution = context.get(
            "institutional",
            {}
        )


        if not institution:
            return {}


        return {
            "institutional": {
                "inferred_role":
                    self._classify_institution(
                        institution
                    )
            }
        }



    def _infer_environmental(
        self,
        context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        Infer environmental relationships.

        Example:

        domain:
            agriculture

        may imply:

        environmental relevance:
            climate
            soil
        """

        domain = context.get("domain")


        if domain == "agriculture":

            return {
                "environmental": {
                    "relevant_factors": [
                        "rainfall",
                        "temperature",
                        "soil"
                    ]
                }
            }


        return {}



    def _apply_rules(
        self,
        context,
        metadata
    ):

        output = {}

        for rule in self.rules:

            if rule.matches(
                context,
                metadata
            ):
                output.update(
                    rule.execute()
                )

        return output



    def _classify_institution(
        self,
        institution
    ):

        name = str(
            institution
        ).lower()


        if "ministry" in name:
            return "government_authority"

        if "university" in name:
            return "research_institution"

        if "ngo" in name:
            return "civil_society"

        return "unknown"
