from context.engine.adapters.asset_adapter import AssetAdapter



def test_active_asset(sample_asset):

    adapter = AssetAdapter()


    lifecycle = adapter.get_lifecycle(
        sample_asset
    )


    assert lifecycle["status"] == "active"



def test_version_tracking(sample_asset):

    adapter = AssetAdapter()


    lifecycle = adapter.get_lifecycle(
        sample_asset
    )


    assert lifecycle["version"] == "1.0.0"
