import tempfile
from pathlib import Path
from context.providers.yaml_context_provider import YamlContextProvider


def test_yaml_provider_applies_normalizers():
    # YAML uses valid registry keys
    yaml_content = """
institutional:
  identifier: "test_geo"
spatial:
  region: "  nbi  "
temporal:
  reporting_period: "  2025-Q1  "
"""
    with tempfile.TemporaryDirectory() as tmpdir:
        dir_path = Path(tmpdir)
        yaml_file = dir_path / "test.yaml"
        yaml_file.write_text(yaml_content)

        provider = YamlContextProvider(dir_path)
        ctx = provider.get("test_geo")

        # Spatial normalizer maps "nbi" -> "Nairobi"
        assert ctx.spatial.region == "Nairobi"
        # Temporal normalizer strips whitespace
        assert ctx.temporal.reporting_period == "2025-Q1"
