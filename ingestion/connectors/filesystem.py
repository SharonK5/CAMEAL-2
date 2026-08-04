from pathlib import Path

from .base import BaseConnector
from .models import RawArtifact


class FileSystemConnector(BaseConnector):

    name = "filesystem"


    def connect(self, config=None):
        return True


    def fetch(self, source):

        path = Path(source)

        if not path.exists():
            raise FileNotFoundError(
                source
            )


        return RawArtifact(

            source_type="filesystem",

            location=str(path),

            content=path.read_bytes(),

            metadata={
                "filename": path.name,
                "size": path.stat().st_size,
            }
        )


    def close(self):
        pass
