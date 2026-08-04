"""
NFS connector.

Reads files from mounted NFS shares.

The connector assumes the share is already mounted
by the operating system.
"""

from pathlib import Path


class NFSConnector:

    connector_name = "nfs"

    def __init__(self, mount_point: str):
        self.mount = Path(mount_point)

    def connect(self):
        return self.mount.exists()

    def disconnect(self):
        pass

    def discover(self):

        return [
            p
            for p in self.mount.rglob("*")
            if p.is_file()
        ]

    def read(self, path):
        return Path(path).read_bytes()

    def metadata(self, path):

        p = Path(path)

        stat = p.stat()

        return {
            "size": stat.st_size,
            "modified": stat.st_mtime,
            "path": str(p),
        }

    def health(self):

        return {
            "connector": self.connector_name,
            "mounted": self.mount.exists(),
        }
