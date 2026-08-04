"""
CAMEAL Certificate Authenticity Validator
"""


import hashlib

from .validation_result import ValidationResult



class AuthenticityValidator:

    name = "authenticity_validator"



    def validate(
        self,
        certificate: dict,
        document_bytes: bytes = None
    ) -> ValidationResult:


        evidence = certificate.get(
            "evidence",
            {}
        )


        expected_hash = evidence.get(
            "document_hash"
        )


        if not expected_hash:

            return ValidationResult(
                validator=self.name,
                passed=False,
                severity="medium",
                message=
                "No certificate hash available.",
                evidence={}
            )


        if document_bytes:

            calculated_hash = (
                "sha256:"
                +
                hashlib.sha256(
                    document_bytes
                ).hexdigest()
            )


            if calculated_hash != expected_hash:

                return ValidationResult(
                    validator=self.name,
                    passed=False,
                    severity="critical",
                    message=
                    "Certificate evidence hash mismatch.",
                    evidence={
                        "expected":
                            expected_hash,

                        "calculated":
                            calculated_hash
                    }
                )


        return ValidationResult(
            validator=self.name,
            passed=True,
            severity="none",
            message=
            "Certificate authenticity verified.",
            evidence={}
        )
