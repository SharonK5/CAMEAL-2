"""
MinIO Connector.
"""

from __future__ import annotations

from typing import Dict, Iterable

from ..base import BaseConnector


class MinIOConnector(BaseConnector):

    provider = "minio"

    def connect(self):

        print("Connecting to MinIO")

    def disconnect(self):

        print("Disconnecting MinIO")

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
