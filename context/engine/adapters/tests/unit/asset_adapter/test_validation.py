from context.engine.adapters.asset_adapter import AssetAdapter



def test_valid_asset(sample_asset):

    adapter = AssetAdapter()


    result = adapter.validate(
        sample_asset
    )


    assert result is True



def test_invalid_asset():

    adapter = AssetAdapter()


    invalid_asset = {
        "name": "Missing ID"
    }


    result = adapter.validate(
        invalid_asset
    )


    assert result is False
