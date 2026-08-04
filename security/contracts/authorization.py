from abc import ABC, abstractmethod
from typing import Dict, Any


class AuthorizationContract(ABC):
    """
    Authorization decision interface.
    """


    @abstractmethod
    def authorize(
        self,
        identity_id: str,
        resource: str,
        action: str,
        context: Dict[str, Any]
    ) -> bool:
        """
        Determine whether action is allowed.
        """
        pass


    @abstractmethod
    def get_permissions(
        self,
        identity_id: str
    ) -> list[str]:
        """
        Return effective permissions.
        """
        pass
