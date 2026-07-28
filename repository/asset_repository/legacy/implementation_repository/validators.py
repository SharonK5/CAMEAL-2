# repository/decision_memory/implementation_repository/validators.py
from ...foundation.exceptions import ValidationError


class ImplementationValidator:
    @staticmethod
    def validate_program(program: "Program") -> None:
        if not program.name:
            raise ValidationError("Program name is required")
        if not program.domain:
            raise ValidationError("Domain is required")

    @staticmethod
    def validate_project(project: "Project") -> None:
        if not project.name:
            raise ValidationError("Project name is required")

    @staticmethod
    def validate_activity(activity: "Activity") -> None:
        if not activity.name:
            raise ValidationError("Activity name is required")

    @staticmethod
    def validate_milestone(milestone: "Milestone") -> None:
        if not milestone.name:
            raise ValidationError("Milestone name is required")
