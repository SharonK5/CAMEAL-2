# repository/decision_memory/document_repository/validators.py
from ...foundation.exceptions import ValidationError


class DocumentValidator:
    @staticmethod
    def validate_draft(draft: "Draft") -> None:
        if not draft.title:
            raise ValidationError("Draft title is required")
        if not draft.content:
            raise ValidationError("Draft content is required")
        if not draft.domain:
            raise ValidationError("Domain is required")

    @staticmethod
    def validate_reviewed_document(rev: "ReviewedDocument") -> None:
        if not rev.title:
            raise ValidationError("Reviewed document title is required")
        if not rev.content:
            raise ValidationError("Reviewed document content is required")

    @staticmethod
    def validate_approved_document(approved: "ApprovedDocument") -> None:
        if not approved.title:
            raise ValidationError("Approved document title is required")
        if not approved.content:
            raise ValidationError("Approved document content is required")
        if not approved.domain:
            raise ValidationError("Domain is required")
