from unittest.mock import Mock

from context.engine.adapters.asset_adapter import AssetAdapter


def test_get_asset():

    adapter = AssetAdapter()

    adapter.repository = Mock()

    adapter.repository.get_asset.return_value = {
        "id": "asset-001",
        "name": "Climate Dataset"
    }


    asset = adapter.get_asset("asset-001")


    assert asset["id"] == "asset-001"



def test_asset_not_found():

    adapter = AssetAdapter()

    adapter.repository = Mock()

    adapter.repository.get_asset.return_value = None


    result = adapter.get_asset("unknown")


    assert result is None
