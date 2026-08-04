from abc import ABC, abstractmethod
from typing import Optional

from security.services.authentication.models import (
    Credentials,
    AuthenticationResult
)


class AuthenticationContract(ABC):
    """
    Authentication service interface.
    """

    @abstractmethod
    def authenticate(
        self,
        credentials: Credentials
    ) -> AuthenticationResult:
        """
        Authenticate an identity.
        """
        pass


    @abstractmethod
    def logout(
        self,
        session_id: str
    ) -> bool:
        """
        Terminate active session.
        """
        pass


    @abstractmethod
    def validate_session(
        self,
        session_id: str
    ) -> bool:
        """
        Validate active session.
        """
        pass
