# repository/learning_memory/query_history_repository/validators.py
from ...foundation.exceptions import ValidationError


class QueryHistoryValidator:
    @staticmethod
    def validate_query(query: "Query") -> None:
        if not query.user_id:
            raise ValidationError("User ID is required")
        if not query.query_text:
            raise ValidationError("Query text is required")

    @staticmethod
    def validate_response(response: "Response") -> None:
        if not response.query_id:
            raise ValidationError("Query ID is required")
        if not response.response_text:
            raise ValidationError("Response text is required")
        if response.confidence is not None and (response.confidence < 0 or response.confidence > 1):
            raise ValidationError("Confidence must be between 0 and 1")

    @staticmethod
    def validate_feedback(feedback: "Feedback") -> None:
        if not feedback.response_id:
            raise ValidationError("Response ID is required")
        if feedback.rating is not None and (feedback.rating < 0 or feedback.rating > 1):
            raise ValidationError("Rating must be between 0 and 1")
