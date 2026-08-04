# ingestion/tests/unit/test_policy_registry.py
import pytest
from pathlib import Path
from ingestion.registry import PolicyRegistry

def test_load_manifest(tmp_path):
    manifest = tmp_path / "manifest.yaml"
    manifest.write_text("""
version: "1.0"
domain: ingestion
policies:
  chunking:
    file: chunking.yaml
    version: "1.0"
    required: true
    """)
    chunking_yaml = tmp_path / "chunking.yaml"
    chunking_yaml.write_text("default_strategy: semantic")
    registry = PolicyRegistry()
    registry.load_from_manifests(manifest)
    assert "chunking" in registry.list_policies()
    assert registry.get_policy("chunking")["default_strategy"] == "semantic"

def test_override_merge(tmp_path):
    base = tmp_path / "manifest.yaml"
    base.write_text("""
version: "1.0"
domain: ingestion
policies:
  chunking:
    file: chunking.yaml
    version: "1.0"
    required: true
    """)
    base_chunking = tmp_path / "chunking.yaml"
    base_chunking.write_text("default_strategy: semantic\nmax_chunk_size: 1024")

    override_dir = tmp_path / "manifests"
    override_dir.mkdir()
    override = override_dir / "dev.yaml"
    override.write_text("""
version: "1.0"
domain: ingestion
policies:
  chunking:
    file: chunking.yaml
    version: "1.1"
    required: true
    """)
    override_chunking = override_dir / "chunking.yaml"
    override_chunking.write_text("max_chunk_size: 2048")

    registry = PolicyRegistry()
    registry.load_from_manifests(base, [override])
    merged = registry.get_policy("chunking")
    assert merged["default_strategy"] == "semantic"  # from base
    assert merged["max_chunk_size"] == 2048          # from override
