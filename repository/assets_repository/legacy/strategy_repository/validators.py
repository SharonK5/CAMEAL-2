# repository/decision_memory/strategy_repository/validators.py
from ...foundation.exceptions import ValidationError


class StrategyValidator:
    @staticmethod
    def validate_strategy(strategy: "Strategy") -> None:
        if not strategy.title:
            raise ValidationError("Strategy title is required")
        if not strategy.domain:
            raise ValidationError("Domain is required")

    @staticmethod
    def validate_framework(framework: "Framework") -> None:
        if not framework.name:
            raise ValidationError("Framework name is required")
        if not framework.domain:
            raise ValidationError("Domain is required")

    @staticmethod
    def validate_indicator(indicator: "Indicator") -> None:
        if not indicator.name:
            raise ValidationError("Indicator name is required")
        if not indicator.domain:
            raise ValidationError("Domain is required")

    @staticmethod
    def validate_theory_of_change(theory: "TheoryOfChange") -> None:
        if not theory.title:
            raise ValidationError("Theory of Change title is required")
        if not theory.domain:
            raise ValidationError("Domain is required")
