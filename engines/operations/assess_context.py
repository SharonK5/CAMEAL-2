class AssessContextOperation(BaseOperation):

    name = "assess_context"


    def build_pipeline(self):

        return [
            "confidence_scoring",
            "uncertainty_analysis",
            "risk_scoring",
            "quality_assessment"
        ]
