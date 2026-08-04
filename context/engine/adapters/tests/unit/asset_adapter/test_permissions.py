from context.engine.adapters.asset_adapter import AssetAdapter



def test_public_asset_access(sample_asset):

    adapter = AssetAdapter()


    permission = adapter.get_access_policy(
        sample_asset
    )


    assert (
        permission["classification"]
        == "public"
    )



def test_restricted_asset():

    adapter = AssetAdapter()


    asset = {

        "access": {

            "classification":
            "restricted"

        }

    }


    policy = adapter.get_access_policy(asset)


    assert (
        policy["classification"]
        == "restricted"
    )
