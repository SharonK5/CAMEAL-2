class InferContextOperation(BaseOperation):

    name = "infer_context"


    def build_pipeline(self):

        return [
            "context_loading",
            "symbolic_reasoning",
            "graph_reasoning",
            "ml_reasoning",
            "llm_reasoning",
            "confidence_scoring"
        ]
