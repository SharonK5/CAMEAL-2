#!/usr/bin/env python3
"""
Constitutional Registry Builder
Reads meta/*.yaml definitions, scans knowledge directories,
validates artifacts, and builds an SQLite index.
"""

import os
import sys
import yaml
import sqlite3
import hashlib
import argparse
from pathlib import Path

# ----------------------------------------------------------------------
# Configuration
# ----------------------------------------------------------------------
# Locate constitution directory relative to this script
SCRIPT_DIR = Path(__file__).parent.absolute()
KNOWLEDGE_DIR = SCRIPT_DIR.parent / "knowledge"
CONSTITUTION_DIR = KNOWLEDGE_DIR / "constitution"
META_DIR = CONSTITUTION_DIR / "meta"
TRUTH_DIR = CONSTITUTION_DIR / "truth"
REGISTRY_DB = KNOWLEDGE_DIR / ".registry" / "index.db"

# ----------------------------------------------------------------------
# Load meta definitions
# ----------------------------------------------------------------------
def load_yaml(path):
    with open(path, 'r') as f:
        return yaml.safe_load(f)

def load_artifact_types_with_aliases():
    """Return list of types and a dict mapping aliases to type names."""
    types_path = META_DIR / "artifact_types.yaml"
    types = load_yaml(types_path)["types"]
    alias_map = {}
    for t in types:
        alias_map[t["name"]] = t["name"]          # self mapping
        for alias in t.get("aliases", []):
            alias_map[alias] = t["name"]
    return types, alias_map

def load_registry_manifest():
    manifest_path = META_DIR / "registry_manifest.yaml"
    return load_yaml(manifest_path)["discovery"]

def load_schema(type_name):
    """Load the schema file for a given artifact type."""
    types, _ = load_artifact_types_with_aliases()
    for t in types:
        if t["name"] == type_name:
            schema_file = t.get("schema_file")
            if schema_file:
                schema_path = META_DIR / schema_file
                if schema_path.exists():
                    return load_yaml(schema_path)
    return None

# ----------------------------------------------------------------------
# Validator (basic required field check)
# ----------------------------------------------------------------------
def validate_artifact(data, schema):
    """Check that all required fields in the schema are present."""
    if not schema:
        return True, "No schema, skipping validation"
    # Simple recursive required check – extend as needed
    if "properties" in schema:
        required = schema.get("required", [])
        for field in required:
            if field not in data:
                return False, f"Missing required field: {field}"
    return True, "Valid"

# ----------------------------------------------------------------------
# Registry database
# ----------------------------------------------------------------------
def init_db():
    os.makedirs(REGISTRY_DB.parent, exist_ok=True)
    conn = sqlite3.connect(REGISTRY_DB)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS artifacts (
            id TEXT PRIMARY KEY,
            type TEXT,
            file_path TEXT,
            checksum TEXT,
            state TEXT,
            metadata TEXT,
            created_at TIMESTAMP,
            updated_at TIMESTAMP
        )
    ''')
    c.execute('''
        CREATE TABLE IF NOT EXISTS relationships (
            source_id TEXT,
            target_id TEXT,
            relationship_type TEXT,
            FOREIGN KEY(source_id) REFERENCES artifacts(id),
            FOREIGN KEY(target_id) REFERENCES artifacts(id)
        )
    ''')
    conn.commit()
    return conn

def insert_artifact(conn, artifact_id, artifact_type, file_path, checksum, state, metadata):
    c = conn.cursor()
    c.execute('''
        INSERT OR REPLACE INTO artifacts (id, type, file_path, checksum, state, metadata, created_at, updated_at)
        VALUES (?, ?, ?, ?, ?, ?, datetime('now'), datetime('now'))
    ''', (artifact_id, artifact_type, str(file_path), checksum, state, yaml.dump(metadata)))
    conn.commit()

# ----------------------------------------------------------------------
# Main scanning function
# ----------------------------------------------------------------------
def scan_and_register():
    manifest = load_registry_manifest()
    root_dirs = manifest.get("root_directories", [])
    ignore_patterns = manifest.get("ignore", [])
    extensions = manifest.get("file_extensions", [".yaml", ".yml"])
    types, alias_map = load_artifact_types_with_aliases()

    # Build extension -> type mapping
    ext_to_type = {}
    for t in types:
        for ext in t.get("file_extensions", []):
            ext_to_type[ext] = t["name"]

    conn = init_db()

    for root in root_dirs:
        root_path = Path(root)
        if not root_path.is_absolute():
            root_path = CONSTITUTION_DIR / root_path   # relative to constitution/
        if not root_path.exists():
            print(f"Warning: directory {root_path} does not exist, skipping")
            continue
        for file_path in root_path.rglob("*"):
            # Check if file should be ignored
            if any(pattern in str(file_path) for pattern in ignore_patterns):
                continue
            if file_path.suffix not in extensions:
                continue
            # Determine type
            artifact_type = ext_to_type.get(file_path.suffix)
            if not artifact_type:
                try:
                    data = load_yaml(file_path)
                    raw_type = data.get("artifact")
                    if raw_type in alias_map:
                        artifact_type = alias_map[raw_type]
                except Exception as e:
                    print(f"Error reading {file_path}: {e}")
                    continue
            if not artifact_type:
                print(f"Skipping {file_path}: unknown type")
                continue
            # Skip validation for core types (self-defining)
            core_types = ["constitutional_principles", "constitutional_axioms",
                          "constitutional_invariants", "change_control_policy",
                          "constitutional_policy"]
            if artifact_type in core_types:
                valid = True
                msg = "Core type, no validation needed"
                data = load_yaml(file_path) if not 'data' in locals() else data
            else:
                schema = load_schema(artifact_type)
                if not schema:
                    print(f"Skipping {file_path}: no schema for type {artifact_type}")
                    continue
                try:
                    data = load_yaml(file_path)
                except Exception as e:
                    print(f"Error loading {file_path}: {e}")
                    continue
                valid, msg = validate_artifact(data, schema)
                if not valid:
                    print(f"Invalid {file_path}: {msg}")
                    continue
            # Compute checksum
            with open(file_path, 'rb') as f:
                checksum = hashlib.sha256(f.read()).hexdigest()
            # Extract identity and state
            identity = data.get("identity", {})
            artifact_id = identity.get("identifier") or identity.get("id")
            if not artifact_id:
                # Fallback: use file path stem
                artifact_id = file_path.stem
            state = data.get("epistemic_state") or data.get("state") or "UNKNOWN"
            # Store
            insert_artifact(conn, artifact_id, artifact_type, file_path, checksum, state, data)
            print(f"Registered {artifact_id} ({artifact_type}) from {file_path}")

    conn.close()
    print(f"Registry built at {REGISTRY_DB}")

# ----------------------------------------------------------------------
# Command-line entry
# ----------------------------------------------------------------------
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Build constitutional registry")
    parser.add_argument("--reset", action="store_true", help="Drop and recreate database")
    args = parser.parse_args()
    if args.reset and REGISTRY_DB.exists():
        REGISTRY_DB.unlink()
    scan_and_register()
