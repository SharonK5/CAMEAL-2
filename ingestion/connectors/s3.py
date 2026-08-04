import boto3

from .base import BaseConnector
from .models import RawArtifact


class S3Connector(BaseConnector):

    name = "s3"


    def connect(self, config):

        self.client = boto3.client(
            "s3",
            **config
        )


    def fetch(self, source):

        bucket = source["bucket"]

        key = source["key"]


        response = (
            self.client
            .get_object(
                Bucket=bucket,
                Key=key
            )
        )


        return RawArtifact(

            source_type="s3",

            location=f"s3://{bucket}/{key}",

            content=response["Body"].read(),

            metadata={
                "bucket": bucket,
                "key": key,
            }
        )


    def close(self):
        pass
