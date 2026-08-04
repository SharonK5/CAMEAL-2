import requests

from .base import BaseConnector
from .models import RawArtifact


class RESTAPIConnector(BaseConnector):

    name = "rest_api"


    def connect(self, config):
        self.headers = config.get(
            "headers",
            {}
        )


    def fetch(self, source):

        response = requests.get(
            source,
            headers=self.headers,
            timeout=30,
        )

        response.raise_for_status()


        return RawArtifact(

            source_type="rest_api",

            location=source,

            content=response.content,

            metadata={
                "status_code":
                    response.status_code,
                "headers":
                    dict(response.headers),
            }
        )


    def close(self):
        pass
