"""
OpenStack Swift Connector.
"""

from __future__ import annotations

from typing import Dict, Iterable

from ..base import BaseConnector


class SwiftConnector(BaseConnector):

    provider = "swift"

    def connect(self):

        print("Connecting to OpenStack Swift")

    def disconnect(self):

        print("Disconnecting Swift")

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
