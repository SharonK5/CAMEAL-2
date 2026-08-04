"""
CAMEAL Context Engine Adapter Tests

Shared pytest fixtures for adapter testing.
"""

import pytest
from pathlib import Path
from datetime import datetime, timezone


# ---------------------------------------------------------
# Paths
# ---------------------------------------------------------

@pytest.fixture
def test_root():
    """
    Root directory for adapter test resources.
    """
    return Path(__file__).parent / "fixtures"


# ---------------------------------------------------------
# Sample Context Objects
# ---------------------------------------------------------

@pytest.fixture
def sample_context():
    """
    Standard CAMEAL context object.
    """

    return {

        "spatial": {
            "country": "Kenya",
            "county": "Kakamega"
        },

        "temporal": {
            "year": 2026,
            "period": "annual"
        },

        "jurisdictional": {
            "authority": "County Government of Kakamega"
        },

        "institutional": {
            "owner": "CAMEAL"
        },

        "operational": {
            "lifecycle": "active"
        }
    }


# ---------------------------------------------------------
# Sample Asset
# ---------------------------------------------------------

@pytest.fixture
def sample_asset():

    return {

        "asset_id": "asset-001",

        "type": "dataset",

        "name": "Climate Risk Dataset",

        "domain": "climate",

        "created_at":
            datetime.now(timezone.utc).isoformat()

    }


# ---------------------------------------------------------
# Sample Source
# ---------------------------------------------------------

@pytest.fixture
def sample_source():

    return {

        "source_id":
            "source-world-bank-climate",

        "name":
            "World Bank Climate Dataset",

        "ownership":
            "international",

        "institution":
            "World Bank",

        "domain":
            "climate",

        "license":
            "open",

        "authority_level":
            "high"

    }


# ---------------------------------------------------------
# Sample Ontology Entity
# ---------------------------------------------------------

@pytest.fixture
def sample_entity():

    return {

        "id":
            "location.ke.kakamega",

        "type":
            "county",

        "label":
            "Kakamega County",

        "parent":
            "Kenya"

    }


# ---------------------------------------------------------
# Sample Query
# ---------------------------------------------------------

@pytest.fixture
def sample_query():

    return {

        "query":
            "What are drought risks in Kakamega?",

        "intent":
            "decision_support",

        "domain":
            "climate"

    }


# ---------------------------------------------------------
# Mock Repository Clients
# ---------------------------------------------------------

@pytest.fixture
def mock_source_repository():

    class MockSourceRepository:

        def get_source(self, source_id):

            return {

                "id": source_id,

                "name":
                    "Mock Source",

                "domain":
                    "climate"

            }


    return MockSourceRepository()



@pytest.fixture
def mock_asset_repository():

    class MockAssetRepository:

        def get_asset(self, asset_id):

            return {

                "id": asset_id,

                "type":
                    "dataset"

            }


    return MockAssetRepository()



@pytest.fixture
def mock_knowledge_repository():

    class MockKnowledgeRepository:

        def find_context(self, entity):

            return {

                "domain":
                    "climate"

            }


    return MockKnowledgeRepository()



# ---------------------------------------------------------
# Adapter Configuration
# ---------------------------------------------------------

@pytest.fixture
def adapter_config():

    return {

        "environment":
            "test",

        "logging":
            False,

        "cache_enabled":
            False

    }
