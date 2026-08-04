"""
CAMEAL Context Extraction Engine

Purpose:
    Extract context signals from assets, sources, queries,
    and knowledge objects.

Pipeline position:

    Raw Object
        |
        v
    Context Extraction
        |
        v
    Normalization
        |
        v
    Matching
        |
        v
    Resolution

"""

from typing import Dict, Any, List
from datetime import datetime


class ContextExtractor:
    """
    Extracts candidate context dimensions.

    Does not resolve conflicts.
    Does not assign confidence.
    Does not enforce mandatory dimensions.
    """

    def __init__(self):
        self.extractors = [
            self.extract_spatial,
            self.extract_temporal,
            self.extract_institutional,
            self.extract_jurisdictional,
            self.extract_operational,
        ]


    def extract(self, obj: Dict[str, Any]) -> Dict[str, Any]:
        """
        Main extraction entry point.
        """

        context = {}

        for extractor in self.extractors:
            result = extractor(obj)

            if result:
                context.update(result)

        return {
            "extracted_at": datetime.utcnow().isoformat(),
            "context": context
        }


    def extract_spatial(
        self,
        obj: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        Extract geographic information.
        """

        spatial = {}

        metadata = obj.get("metadata", {})

        for field in [
            "country",
            "region",
            "county",
            "location",
            "coordinates"
        ]:
            if field in metadata:
                spatial[field] = metadata[field]


        if spatial:
            return {
                "spatial": spatial
            }

        return {}


    def extract_temporal(
        self,
        obj: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        Extract time references.
        """

        temporal = {}

        metadata = obj.get("metadata", {})

        for field in [
            "created",
            "updated",
            "date",
            "period",
            "year"
        ]:
            if field in metadata:
                temporal[field] = metadata[field]


        if temporal:
            return {
                "temporal": temporal
            }

        return {}


    def extract_institutional(
        self,
        obj: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        Extract organizations and actors.
        """

        institutional = {}

        metadata = obj.get("metadata", {})

        for field in [
            "owner",
            "publisher",
            "custodian",
            "organization"
        ]:
            if field in metadata:
                institutional[field] = metadata[field]


        if institutional:
            return {
                "institutional": institutional
            }

        return {}


    def extract_jurisdictional(
        self,
        obj: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        Extract governance and authority signals.
        """

        jurisdictional = {}

        metadata = obj.get("metadata", {})

        for field in [
            "authority",
            "regulator",
            "policy",
            "legislation"
        ]:
            if field in metadata:
                jurisdictional[field] = metadata[field]


        if jurisdictional:
            return {
                "jurisdictional": jurisdictional
            }

        return {}


    def extract_operational(
        self,
        obj: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        Extract workflow and usage context.
        """

        operational = {}

        metadata = obj.get("metadata", {})

        for field in [
            "type",
            "purpose",
            "workflow",
            "access",
            "status"
        ]:
            if field in metadata:
                operational[field] = metadata[field]


        if operational:
            return {
                "operational": operational
            }

        return {}
