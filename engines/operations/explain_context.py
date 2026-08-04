class ExplainContextOperation(BaseOperation):

    name = "explain_context"


    def build_pipeline(self):

        return [
            "evidence_trace",
            "reasoning_trace",
            "decision_explanation",
            "human_summary"
        ]
