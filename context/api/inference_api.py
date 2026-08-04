"""
Inference API

Public reasoning interface.
"""

from ..inference.inference_manager import InferenceManager


class InferenceAPI:
    """
    External inference boundary.

    Supports:
    - symbolic reasoning
    - graph reasoning
    - ML inference
    - LLM reasoning
    """

    def __init__(
        self,
        inference_manager: InferenceManager,
    ):
        self._manager = inference_manager


    def infer(
        self,
        context,
        mode: str = "hybrid",
    ):
        """
        Execute inference.

        mode examples:
        - symbolic
        - ontology
        - graph
        - ml
        - llm
        - hybrid
        """

        return self._manager.run(
            context=context,
            mode=mode,
        )


    def explain(
        self,
        inference_result,
    ):
        """
        Generate inference explanation.
        """

        return self._manager.explain(
            inference_result
        )
