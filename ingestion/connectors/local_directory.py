from pathlib import Path
from datetime import datetime, timezone

from .base import BaseConnector
from .models import RawArtifact


class LocalDirectoryConnector(BaseConnector):

    name = "local_directory"


    def connect(self, config):

        self.root = Path(
            config["path"]
        )

        if not self.root.exists():
            raise FileNotFoundError(
                self.root
            )


    def fetch(self, source=None):

        artifacts = []

        recursive = True


        files = (
            self.root.rglob("*")
            if recursive
            else self.root.glob("*")
        )


        for file in files:

            if file.is_file():

                artifacts.append(

                    RawArtifact(

                        source_type=
                        "local_directory",

                        location=
                        str(file),

                        content=
                        file.read_bytes(),

                        metadata={

                            "filename":
                            file.name,

                            "extension":
                            file.suffix,

                            "size":
                            file.stat().st_size,

                            "modified":
                            datetime.fromtimestamp(
                                file.stat().st_mtime,
                                timezone.utc
                            )

                        }
                    )
                )


        return artifacts



    def close(self):
        pass
