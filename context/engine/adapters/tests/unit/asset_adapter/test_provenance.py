from context.engine.adapters.asset_adapter import AssetAdapter



def test_asset_provenance(sample_asset):

    adapter = AssetAdapter()


    provenance = adapter.get_provenance(
        sample_asset
    )


    assert (
        provenance["source"]
        == "Copernicus Climate Data Store"
    )



def test_provenance_date(sample_asset):

    adapter = AssetAdapter()


    provenance = adapter.get_provenance(
        sample_asset
    )


    assert (
        provenance["created"]
        == "2025-01-01"
    )
