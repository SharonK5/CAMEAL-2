"""
Checksum utilities.
"""

from __future__ import annotations

import hashlib
from pathlib import Path


class Checksum:
    """
    Computes cryptographic checksums.
    """

    DEFAULT_ALGORITHM = "sha256"

    @classmethod
    def compute_bytes(
        cls,
        data: bytes,
        algorithm: str = DEFAULT_ALGORITHM,
    ) -> str:
        """
        Compute checksum from bytes.
        """

        hasher = hashlib.new(algorithm)
        hasher.update(data)

        return hasher.hexdigest()

    @classmethod
    def compute_file(
        cls,
        path: str | Path,
        algorithm: str = DEFAULT_ALGORITHM,
        chunk_size: int = 1024 * 1024,
    ) -> str:
        """
        Compute checksum for a file.
        """

        hasher = hashlib.new(algorithm)

        with open(path, "rb") as f:
            while True:
                chunk = f.read(chunk_size)

                if not chunk:
                    break

                hasher.update(chunk)

        return hasher.hexdigest()
