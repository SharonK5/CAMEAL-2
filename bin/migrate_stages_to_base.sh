#!/bin/bash

echo "Migrating stages to use BaseStage..."

# Find all stage files
for file in ingestion/stages/*.py; do
    # Skip base_stage.py and __init__.py
    if [[ "$file" == "ingestion/stages/base_stage.py" ]] || [[ "$file" == "ingestion/stages/__init__.py" ]]; then
        continue
    fi

    echo "Processing $file..."

    # Replace Stage imports with BaseStage
    sed -i 's/from ingestion.contracts import Stage/from ingestion.stages.base_stage import BaseStage/g' "$file"

    # Replace Stage inheritance with BaseStage
    sed -i 's/class \([A-Za-z_][A-Za-z0-9_]*\)(Stage):/class \1(BaseStage):/g' "$file"

    # Replace process() with execute() if process exists but execute doesn't
    if grep -q "def process(" "$file" && ! grep -q "def execute(" "$file"; then
        echo "  Converting process() to execute() in $file"
        sed -i 's/def process(/def execute(/g' "$file"
    fi
done

echo "Migration complete!"
