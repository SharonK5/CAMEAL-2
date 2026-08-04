"""
Format validation.

Checks whether incoming content
is a supported data format.
"""

from pathlib import Path

from .base_validator import BaseValidator
from .validation_result import ValidationResult



class FormatValidator(BaseValidator):

    name = "format"


    SUPPORTED_FORMATS = {

        ".pdf",
        ".doc",
        ".docx",
        ".xls",
        ".xlsx",
        ".csv",
        ".json",
        ".xml",
        ".yaml",
        ".txt",
        ".md",
        ".png",
        ".jpg",
        ".jpeg",
    }


    def validate(self, data):

        result = ValidationResult(
            validator=self.name,
            passed=True
        )


        filename = None


        if isinstance(data, dict):

            filename = data.get(
                "filename"
            )


        elif isinstance(data, str):

            filename = data


        if not filename:

            result.add_error(
                "Missing filename or format information"
            )

            return result



        extension = (
            Path(filename)
            .suffix
            .lower()
        )


        if extension not in self.SUPPORTED_FORMATS:

            result.add_error(
                f"Unsupported format: {extension}"
            )


        result.metadata["format"] = extension


        return result
