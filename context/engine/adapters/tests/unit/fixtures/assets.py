"""
Reusable test fixtures for Asset Adapter.
"""

import pytest


@pytest.fixture
def sample_asset():

    return {
        "id": "asset-001",
        "name": "ERA5 Climate Dataset",
        "type": "dataset",

        "metadata": {
            "domain": "climate",
            "format": "netcdf",
            "owner": "Copernicus"
        },

        "lifecycle": {
            "status": "active",
            "version": "1.0.0"
        },

        "access": {
            "classification": "public"
        },

        "provenance": {
            "source": "Copernicus Climate Data Store",
            "created": "2025-01-01"
        },

        "context": {
            "spatial": {
                "country": "Kenya"
            }
        }
    }
