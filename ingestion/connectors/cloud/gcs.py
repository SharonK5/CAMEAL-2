"""
Google Cloud Storage Connector.
"""

from __future__ import annotations

from typing import Dict, Iterable

from ..base import BaseConnector


class GCSConnector(BaseConnector):

    provider = "gcs"

    def connect(self):

        print("Connecting to Google Cloud Storage")

    def disconnect(self):

        print("Disconnecting GCS")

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
