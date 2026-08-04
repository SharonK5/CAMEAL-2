"""
Shared authentication helpers.

Connector implementations may extend these
for provider-specific authentication.
"""

from dataclasses import dataclass
from typing import Optional


@dataclass
class Credentials:

    username: Optional[str] = None

    password: Optional[str] = None

    token: Optional[str] = None

    api_key: Optional[str] = None

    client_id: Optional[str] = None

    client_secret: Optional[str] = None


class AuthenticationProvider:

    def authenticate(self, credentials: Credentials):

        """
        Base authentication hook.

        Provider connectors should override
        when required.
        """

        return credentials
