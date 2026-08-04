"""
CAMEAL Context Matching Engine

Purpose:
    Determines which context dimensions, enrichment sources,
    validation requirements, and policies apply to an object.

The matcher does NOT resolve context values.
It only determines WHAT context is required.

Flow:

Object
   |
   v
ContextMatcher
   |
   v
Context Profile
   |
   +--> resolver.py
   +--> enrichment.py
   +--> validation.py

"""

from pathlib import Path
from typing import Dict, List, Any
import yaml


class ContextMatcher:
    """
    Matches objects against context matching rules.
    """

    def __init__(
        self,
        rules_path: str
    ):

        self.rules_path = Path(rules_path)

        self.rules = self._load_rules()


    def _load_rules(self) -> List[Dict[str, Any]]:
        """
        Load matching rules from YAML.
        """

        with open(
            self.rules_path,
            "r",
            encoding="utf-8"
        ) as file:

            data = yaml.safe_load(file)

        return data.get(
            "rules",
            []
        )


    def match(
        self,
        obj: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        Match an object against applicable rules.

        Returns:
            Context profile
        """

        matched_rules = []

        required_context = set()

        optional_context = set()

        enrichment_sources = set()

        additional_requirements = set()


        for rule in self.rules:

            if self._rule_matches(
                rule,
                obj
            ):

                matched_rules.append(
                    rule["id"]
                )


                required_context.update(
                    rule.get(
                        "required_context",
                        []
                    )
                )


                optional_context.update(
                    rule.get(
                        "optional_context",
                        []
                    )
                )


                enrichment_sources.update(
                    rule.get(
                        "enrichment_sources",
                        []
                    )
                )


                additional_requirements.update(
                    rule.get(
                        "additional_requirements",
                        []
                    )
                )


        return {

            "object_id":
                obj.get("id"),


            "object_type":
                obj.get(
                    "type",
                    "unknown"
                ),


            "matched_rules":
                matched_rules,


            "required_context":
                sorted(
                    required_context
                ),


            "optional_context":
                sorted(
                    optional_context
                ),


            "enrichment_sources":
                sorted(
                    enrichment_sources
                ),


            "additional_requirements":
                sorted(
                    additional_requirements
                ),


            "confidence":
                self._calculate_confidence(
                    matched_rules
                )

        }


    def _rule_matches(
        self,
        rule: Dict[str, Any],
        obj: Dict[str, Any]
    ) -> bool:
        """
        Determine whether a rule applies.
        """

        applies = rule.get(
            "applies_to",
            {}
        )


        # Match object type

        object_types = applies.get(
            "object_types",
            []
        )

        if object_types:

            if obj.get("type") not in object_types:

                return False



        # Match domain

        domains = applies.get(
            "domains",
            []
        )

        object_domains = obj.get(
            "domains",
            []
        )


        if domains:

            if not any(
                domain in domains
                for domain in object_domains
            ):

                return False



        # Match category

        categories = applies.get(
            "categories",
            []
        )

        if categories:

            if obj.get(
                "category"
            ) not in categories:

                return False



        # Match query type

        query_types = applies.get(
            "query_types",
            []
        )

        if query_types:

            if obj.get(
                "query_type"
            ) not in query_types:

                return False


        return True



    def _calculate_confidence(
        self,
        matched_rules: List[str]
    ) -> float:
        """
        Estimate matching confidence.

        More specific matching rules increase confidence.
        """

        if not matched_rules:

            return 0.0


        if len(matched_rules) == 1:

            return 0.75


        if len(matched_rules) >= 3:

            return 0.95


        return 0.85



if __name__ == "__main__":


    matcher = ContextMatcher(

        "policies/matching_rules.yaml"

    )


    climate_dataset = {

        "id":
            "era5_temperature_001",

        "type":
            "dataset",

        "domains":
            [
                "climate"
            ]

    }


    result = matcher.match(
        climate_dataset
    )


    print(
        yaml.dump(
            result,
            sort_keys=False
        )
    )
