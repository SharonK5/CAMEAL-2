# repository/data_memory/raw_repository/connectors/api_connector.py
"""
API connector for external data ingestion.
"""

from typing import Dict, Any, Optional
import requests


class APIConnector:
    """Connector for REST API data sources."""

    def __init__(self, base_url: str, auth_token: Optional[str] = None):
        self._base_url = base_url.rstrip("/")
        self._auth_token = auth_token
        self._session = requests.Session()
        if auth_token:
            self._session.headers.update({"Authorization": f"Bearer {auth_token}"})

    def fetch(self, endpoint: str, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Fetch data from an API endpoint."""
        url = f"{self._base_url}/{endpoint.lstrip('/')}"
        response = self._session.get(url, params=params)
        response.raise_for_status()
        return response.json()
