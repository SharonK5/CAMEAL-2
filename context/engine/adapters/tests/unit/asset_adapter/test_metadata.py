from context.engine.adapters.asset_adapter import AssetAdapter


def test_extract_metadata(sample_asset):

    adapter = AssetAdapter()


    metadata = adapter.get_metadata(
        sample_asset
    )


    assert metadata["domain"] == "climate"

    assert metadata["owner"] == "Copernicus"



def test_metadata_contains_type(sample_asset):

    adapter = AssetAdapter()


    metadata = adapter.get_metadata(
        sample_asset
    )


    assert metadata["type"] == "dataset"
