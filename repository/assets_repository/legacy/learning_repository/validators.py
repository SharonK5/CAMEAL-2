# repository/learning_memory/learning_repository/validators.py
from ...foundation.exceptions import ValidationError


class LearningValidator:
    @staticmethod
    def validate_lesson(lesson: "Lesson") -> None:
        if not lesson.title:
            raise ValidationError("Lesson title is required")
        if not lesson.domain:
            raise ValidationError("Domain is required")
        if not lesson.source:
            raise ValidationError("Lesson source is required")

    @staticmethod
    def validate_feedback(feedback: "FeedbackSignal") -> None:
        if not feedback.entity_id:
            raise ValidationError("Feedback entity ID is required")
        if not feedback.feedback:
            raise ValidationError("Feedback text is required")
        if feedback.rating is not None and (feedback.rating < 0 or feedback.rating > 1):
            raise ValidationError("Rating must be between 0 and 1")

    @staticmethod
    def validate_adaptation(adaptation: "AdaptationEvent") -> None:
        if not adaptation.description:
            raise ValidationError("Adaptation description is required")
        if not adaptation.domain:
            raise ValidationError("Domain is required")
