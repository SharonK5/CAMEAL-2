"""
Intent Classification.

Can support:
- rules
- ML models
- LLM classifiers
"""

from typing import Dict


class IntentClassifier:


    def __init__(
        self,
        model=None,
    ):

        self.model = model



    def classify(
        self,
        query: str,
    ) -> Dict:
        """
        Returns candidate intent.
        """

        if self.model:

            return self.model.predict(
                query
            )


        return {
            "intent_type":
                "information_retrieval",

            "domain":
                "general",

            "confidence":
                0.5,
        }
