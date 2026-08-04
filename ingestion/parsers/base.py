from abc import ABC, abstractmethod
from pathlib import Path


class BaseParser(ABC):

    supported_extensions: list[str] = []


    def supports(
        self,
        file_path: Path,
    ) -> bool:

        return (
            file_path.suffix.lower()
            in self.supported_extensions
        )


    @abstractmethod
    def parse(
        self,
        file_path: Path,
        metadata: dict | None = None,
    ) -> dict:
        """
        Parse a document from source path.
        """
        pass
