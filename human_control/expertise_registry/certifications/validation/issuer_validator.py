"""
CAMEAL Certificate Issuer Validator
"""


from .validation_result import ValidationResult


class IssuerValidator:

    name = "issuer_validator"


    def __init__(
        self,
        issuer_registry
    ):

        self.issuer_registry = issuer_registry



    def validate(
        self,
        certificate: dict
    ) -> ValidationResult:


        issuer_id = (
            certificate
            .get("issuer", {})
            .get("issuer_id")
        )


        issuer = self.issuer_registry.get(
            issuer_id
        )


        if not issuer:

            return ValidationResult(
                validator=self.name,
                passed=False,
                severity="critical",
                message=
                "Issuer is not registered.",
                evidence={
                    "issuer_id": issuer_id
                }
            )


        if issuer.get(
            "status"
        ) != "approved":

            return ValidationResult(
                validator=self.name,
                passed=False,
                severity="high",
                message=
                "Issuer is not approved.",
                evidence={
                    "issuer_id": issuer_id
                }
            )


        return ValidationResult(
            validator=self.name,
            passed=True,
            severity="none",
            message=
            "Issuer verified.",
            evidence={
                "issuer_id": issuer_id
            }
        )
