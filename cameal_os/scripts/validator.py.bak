#!/usr/bin/env python3
"""
Validate a single YAML file against its constitutional schema.
"""

import sys
import yaml
import argparse
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent))
from registry_builder import load_artifact_types, load_schema, validate_artifact

def main():
    parser = argparse.ArgumentParser(description="Validate a YAML artifact against its schema")
    parser.add_argument("file", help="Path to the YAML file to validate")
    args = parser.parse_args()

    file_path = Path(args.file)
    if not file_path.exists():
        print(f"File not found: {file_path}")
        sys.exit(1)

    try:
        data = yaml.safe_load(file_path.open())
    except Exception as e:
        print(f"Error loading YAML: {e}")
        sys.exit(1)

    # Determine type
    artifact_type = data.get("artifact")
    if not artifact_type:
        print("No 'artifact' field found; cannot determine type")
        sys.exit(1)

    schema = load_schema(artifact_type)
    if not schema:
        print(f"No schema found for type '{artifact_type}'")
        sys.exit(1)

    valid, msg = validate_artifact(data, schema)
    if valid:
        print(f"✅ {file_path} is valid.")
        sys.exit(0)
    else:
        print(f"❌ {file_path} is invalid: {msg}")
        sys.exit(1)

if __name__ == "__main__":
    main()
