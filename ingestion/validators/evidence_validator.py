"""
Evidence quality validation.

Determines whether an ingested object
can become governed evidence.
"""

from .base_validator import BaseValidator
from .validation_result import ValidationResult



class EvidenceValidator(BaseValidator):

    name = "evidence"


    REQUIRED_FIELDS = [

        "content",

        "source",

        "timestamp"

    ]


    def validate(self, data):

        result = ValidationResult(
            validator=self.name,
            passed=True
        )


        if isinstance(data, dict):

            evidence = data

        else:

            evidence = getattr(
                data,
                "__dict__",
                {}
            )



        for field in self.REQUIRED_FIELDS:

            if not evidence.get(field):

                result.add_error(
                    f"Missing evidence attribute: {field}"
                )



        content = evidence.get(
            "content"
        )


        if content:

            if len(str(content).strip()) < 20:

                result.add_warning(
                    "Evidence content is very short"
                )



        result.metadata.update({

            "evidence_type":
                evidence.get(
                    "type",
                    "unknown"
                )

        })


        return result
