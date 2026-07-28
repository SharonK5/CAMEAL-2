# repository/learning_memory/evaluation_repository/validators.py
from ...foundation.exceptions import ValidationError


class EvaluationValidator:
    @staticmethod
    def validate_evaluation(evaluation: "Evaluation") -> None:
        if not evaluation.title:
            raise ValidationError("Evaluation title is required")
        if not evaluation.domain:
            raise ValidationError("Domain is required")

    @staticmethod
    def validate_lesson(lesson: "LessonLearned") -> None:
        if not lesson.title:
            raise ValidationError("Lesson title is required")
        if not lesson.description:
            raise ValidationError("Lesson description is required")
        if not lesson.domain:
            raise ValidationError("Domain is required")

    @staticmethod
    def validate_recommendation(recommendation: "Recommendation") -> None:
        if not recommendation.title:
            raise ValidationError("Recommendation title is required")
        if not recommendation.domain:
            raise ValidationError("Domain is required")
