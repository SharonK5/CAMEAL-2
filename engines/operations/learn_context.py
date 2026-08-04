class LearnContextOperation(BaseOperation):

    name = "learn_context"


    def build_pipeline(self):

        return [
            "feedback_collection",
            "performance_analysis",
            "calibration",
            "adaptation",
            "policy_recommendation"
        ]
