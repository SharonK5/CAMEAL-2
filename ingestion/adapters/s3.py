# ingestion/adapters/s3.py
class S3Adapter:
    def read_object(self, bucket: str, key: str) -> bytes:
        # Stub
        return b"dummy content"
