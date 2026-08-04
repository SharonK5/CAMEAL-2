# repository/data_memory/evidence_repository/validators.py
from ...foundation.exceptions import ValidationError


class EvidenceValidator:
    """Validator for evidence objects."""

    @staticmethod
    def validate_evidence(evidence: "EvidenceObject") -> None:
        """Validate an evidence object before storage."""
        if not evidence.title:
            raise ValidationError("Evidence title is required")
        if not evidence.claims:
            raise ValidationError("Evidence must have at least one claim")
        if not evidence.source:
            raise ValidationError("Evidence source is required")

        # Validate each claim
        for claim in evidence.claims:
            if not claim.claim:
                raise ValidationError("Claim text is required")
            if claim.confidence < 0 or claim.confidence > 1:
                raise ValidationError("Confidence must be between 0 and 1")
            if not claim.source_id:
                raise ValidationError("Claim must have a source ID")
