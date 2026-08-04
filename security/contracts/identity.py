from abc import ABC, abstractmethod
from typing import Optional


class IdentityContract(ABC):


    @abstractmethod
    def create_identity(
        self,
        identity_data: dict
    ):
        pass


    @abstractmethod
    def get_identity(
        self,
        identity_id: str
    ):
        pass


    @abstractmethod
    def disable_identity(
        self,
        identity_id: str
    ):
        pass


    @abstractmethod
    def verify_identity(
        self,
        identity_id: str
    ) -> bool:
        pass
