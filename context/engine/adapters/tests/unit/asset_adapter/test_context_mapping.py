from context.engine.adapters.asset_adapter import AssetAdapter



def test_asset_to_context(sample_asset):

    adapter = AssetAdapter()


    context = adapter.build_context(
        sample_asset
    )


    assert context["spatial"]["country"] == "Kenya"


    assert (
        context["institutional"]["owner"]
        == "Copernicus"
    )


    assert (
        context["operational"]["asset_type"]
        == "dataset"
    )
