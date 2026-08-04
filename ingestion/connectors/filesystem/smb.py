"""
SMB/CIFS connector.

Supports Windows file shares.

Implementation intentionally abstracts the
underlying SMB client library.
"""

from typing import Dict


class SMBConnector:

    connector_name = "smb"

    def __init__(
        self,
        server: str,
        share: str,
        username: str,
        password: str,
    ):
        self.server = server
        self.share = share
        self.username = username
        self.password = password

    def connect(self):
        """
        Establish SMB session.

        Actual implementation should use smbprotocol
        or pysmb.
        """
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
