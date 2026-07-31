from context.normalizers import get_normalizer

def test_spatial_normalizer_aliases():
    n = get_normalizer("spatial")
    assert n.normalize("  nbi  ")["normalized"] == "Nairobi"
    assert n.normalize("Kakamega")["normalized"] == "Kakamega"
    assert n.normalize("Unknown")["normalized"] == "Unknown"
