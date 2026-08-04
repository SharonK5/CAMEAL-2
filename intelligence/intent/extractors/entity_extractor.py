"""
Entity extraction.
"""

from dataclasses import dataclass
from typing import List


@dataclass
class Entity:

    name: str
    entity_type: str
    confidence: float = 1.0



class EntityExtractor:
    """
    Extracts named concepts from requests.
    """

    def __init__(
        self,
        ontology=None,
        model=None,
    ):

        self.ontology = ontology
        self.model = model



    def extract(
        self,
        text: str,
    ) -> List[Entity]:

        entities = []

        if self.model:

            entities = self.model.extract(text)

        elif self.ontology:

            entities = (
                self.ontology.match(text)
            )

        return entities
