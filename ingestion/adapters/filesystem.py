# ingestion/adapters/filesystem.py
class FileSystemAdapter:
    def read_file(self, path: str) -> bytes:
        with open(path, "rb") as f:
            return f.read()
