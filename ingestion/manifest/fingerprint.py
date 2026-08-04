"""
Content fingerprinting utilities.

Generates deterministic fingerprints for artifact content.
"""

from __future__ import annotations

import hashlib
from typing import Union


class FingerprintGenerator:
    """
    Generates deterministic fingerprints for artifact content.
    """

    DEFAULT_ALGORITHM = "sha256"

    @classmethod
    def generate(
        cls,
        content: Union[bytes, str],
        algorithm: str = DEFAULT_ALGORITHM,
    ) -> str:
        """
        Generate a fingerprint.

        Parameters
        ----------
        content:
            Raw bytes or text.

        algorithm:
            Any hashlib-supported algorithm.

        Returns
        -------
        str
            Hex digest.
        """

        if isinstance(content, str):
            content = content.encode("utf-8")

        hasher = hashlib.new(algorithm)
        hasher.update(content)

        return hasher.hexdigest()
