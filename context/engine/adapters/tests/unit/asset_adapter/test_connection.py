import pytest

from context.engine.adapters.asset_adapter import AssetAdapter


def test_adapter_initialization():

    adapter = AssetAdapter()

    assert adapter is not None



def test_health_check():

    adapter = AssetAdapter()

    result = adapter.health_check()

    assert result is True
