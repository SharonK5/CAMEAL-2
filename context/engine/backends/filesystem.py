"""
Filesystem cache backend.

Used for:
- offline deployments
- edge environments
- local CAMEAL nodes
"""


import json
from pathlib import Path



class FileSystemCache:


    def __init__(
        self,
        directory="cache_store"
    ):

        self.directory = Path(directory)

        self.directory.mkdir(
            parents=True,
            exist_ok=True
        )



    def _path(
        self,
        key
    ):

        safe_key = (
            key.replace(
                ":",
                "_"
            )
        )

        return (
            self.directory /
            f"{safe_key}.json"
        )



    def set(
        self,
        key,
        value,
        ttl=None
    ):

        path = self._path(key)

        with open(
            path,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                {
                    "value": value,
                    "ttl": ttl
                },
                file,
                indent=2
            )



    def get(
        self,
        key
    ):

        path = self._path(key)

        if not path.exists():
            return None


        with open(
            path,
            encoding="utf-8"
        ) as file:

            data = json.load(file)


        return data["value"]



    def delete(
        self,
        key
    ):

        path = self._path(key)

        if path.exists():
            path.unlink()



    def keys(self):

        return [
            f.stem
            for f in self.directory.glob(
                "*.json"
            )
        ]
