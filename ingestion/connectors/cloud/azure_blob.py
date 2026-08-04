"""
Azure Blob Storage Connector.
"""

from __future__ import annotations

from typing import Dict, Iterable

from ..base import BaseConnector


class AzureBlobConnector(BaseConnector):

    provider = "azure_blob"

    def connect(self):

        # BlobServiceClient(...)
        print("Connecting to Azure Blob Storage")

    def disconnect(self):

        print("Disconnecting Azure")

    def health(self):

        return True

    def list_objects(
        self,
        path="",
    ) -> Iterable[str]:

        return []

    def read(
        self,
        object_id,
    ):

        raise NotImplementedError

    def metadata(
        self,
        object_id,
    ) -> Dict:

        return {}
