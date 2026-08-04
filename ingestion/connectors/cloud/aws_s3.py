"""
Amazon S3 Connector.
"""

from __future__ import annotations

from typing import Dict, Iterable

from ..base import BaseConnector


class AWSS3Connector(BaseConnector):

    provider = "aws_s3"

    def connect(self):

        # boto3.client(...)
        print("Connecting to Amazon S3")

    def disconnect(self):

        print("Disconnecting S3")

    def health(self) -> bool:

        return True

    def list_objects(
        self,
        path: str = "",
    ) -> Iterable[str]:

        return []

    def read(
        self,
        object_id: str,
    ):

        raise NotImplementedError

    def metadata(
        self,
        object_id: str,
    ) -> Dict:

        return {}
