class ValidateContextOperation(BaseOperation):

    name = "validate_context"


    def build_pipeline(self):

        return [
            "schema_validation",
            "consistency_validation",
            "completeness_validation",
            "provenance_validation"
        ]
