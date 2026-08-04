"""
CAMEAL Certification Verification Engine

Validates expert credentials before
HITL assignment.
"""

from datetime import datetime


class CertificationVerifier:

    def __init__(
        self,
        issuer_registry
    ):
        self.issuer_registry = issuer_registry


    def verify(
        self,
        certificate,
    ):

        results = []

        results.append(
            self._check_issuer(
                certificate
            )
        )

        results.append(
            self._check_expiry(
                certificate
            )
        )

        results.append(
            self._check_status(
                certificate
            )
        )

        return {
            "certificate_id":
                certificate["certificate_id"],

            "verified":
                all(results),

            "checks":
                results
        }


    def _check_issuer(
        self,
        certificate
    ):

        issuer = certificate["issuer"]

        return (
            issuer in self.issuer_registry
        )


    def _check_expiry(
        self,
        certificate
    ):

        expiry = datetime.fromisoformat(
            certificate["expiry_date"]
        )

        return expiry > datetime.utcnow()


    def _check_status(
        self,
        certificate
    ):

        return (
            certificate["verification"]["status"]
            == "verified"
        )
