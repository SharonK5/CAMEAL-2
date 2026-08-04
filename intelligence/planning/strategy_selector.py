class StrategySelector:
    """
    Selects computational approach.
    """

    def select(
        self,
        workflow,
        confidence_required=None
    ):

        if confidence_required == "high":
            return "evidence_first"

        if workflow == "forecasting":
            return "model_assisted"

        return "hybrid_reasoning"
