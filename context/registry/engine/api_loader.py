"""
context/registry/engine/api_loader.py

Enterprise API Registry Loader

Loads registry definitions from REST APIs.
"""

from __future__ import annotations

from abc import ABC
from typing import Dict, Any, Optional
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

from .loader import RegistryLoader


# ==========================================================
# Exceptions
# ==========================================================

class RegistryAPIError(Exception):
    """Base API loader exception."""


class RegistryConnectionError(RegistryAPIError):
    """Cannot connect to registry service."""


class RegistryAuthenticationError(RegistryAPIError):
    """Authentication failed."""


class RegistryResponseError(RegistryAPIError):
    """Unexpected API response."""


# ==========================================================
# API Loader
# ==========================================================

class APIRegistryLoader(RegistryLoader, ABC):
    """
    Loads registries from a REST API.

    Expected endpoints

        GET /registries
        GET /registries/spatial
        GET /registries/temporal
        GET /registries/institutional
    """

    DEFAULT_TIMEOUT = 30

    def __init__(
        self,
        base_url: str,
        token: Optional[str] = None,
        timeout: int = DEFAULT_TIMEOUT,
        verify_ssl: bool = True,
    ):

        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.verify_ssl = verify_ssl

        self.session = self._build_session()

        if token:
            self.session.headers.update(
                {
                    "Authorization": f"Bearer {token}"
                }
            )

        self.session.headers.update(
            {
                "Accept": "application/json"
            }
        )

    # -----------------------------------------------------

    def _build_session(self):

        session = requests.Session()

        retries = Retry(
            total=3,
            backoff_factor=1,
            status_forcelist=[
                429,
                500,
                502,
                503,
                504,
            ],
            allowed_methods=["GET"],
        )

        adapter = HTTPAdapter(max_retries=retries)

        session.mount("https://", adapter)
        session.mount("http://", adapter)

        return session

    # -----------------------------------------------------

    def load(self) -> Dict[str, Dict[str, Any]]:
        """
        Load all registries.
        """

        endpoint = f"{self.base_url}/registries"

        response = self._get(endpoint)

        registries = {}

        for registry in response:

            name = registry["name"]

            registries[name] = self._load_registry(name)

        return registries

    # -----------------------------------------------------

    def _load_registry(self, name):

        endpoint = f"{self.base_url}/registries/{name}"

        return self._get(endpoint)

    # -----------------------------------------------------

    def _get(self, url):

        try:

            response = self.session.get(
                url,
                timeout=self.timeout,
                verify=self.verify_ssl,
            )

        except requests.RequestException as exc:

            raise RegistryConnectionError(
                str(exc)
            ) from exc

        if response.status_code == 401:

            raise RegistryAuthenticationError(
                "Authentication failed."
            )

        if response.status_code >= 400:

            raise RegistryResponseError(
                f"HTTP {response.status_code}"
            )

        try:

            return response.json()

        except ValueError as exc:

            raise RegistryResponseError(
                "Invalid JSON returned."
            ) from exc

    # -----------------------------------------------------

    def registry_exists(self, name):

        try:

            self._load_registry(name)
            return True

        except RegistryAPIError:

            return False

    # -----------------------------------------------------

    def available_registries(self):

        endpoint = f"{self.base_url}/registries"

        response = self._get(endpoint)

        return sorted(
            item["name"]
            for item in response
        )

    # -----------------------------------------------------

    def reload(self):
        """
        Placeholder for future cache invalidation.
        """
        return self.load()
