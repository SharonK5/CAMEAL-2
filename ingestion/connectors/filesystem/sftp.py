"""
SFTP connector.

Secure remote filesystem connector.

Actual implementation should use Paramiko
or AsyncSSH.
"""

from typing import Dict


class SFTPConnector:

    connector_name = "sftp"

    def __init__(
        self,
        hostname: str,
        username: str,
        password: str,
        port: int = 22,
    ):

        self.hostname = hostname
        self.username = username
        self.password = password
        self.port = port

    def connect(self):
        raise NotImplementedError

    def disconnect(self):
        pass

    def discover(self):
        raise NotImplementedError

    def read(self, path):
        raise NotImplementedError

    def metadata(self, path):
        raise NotImplementedError

    def health(self) -> Dict:

        return {
            "connector": self.connector_name
        }
