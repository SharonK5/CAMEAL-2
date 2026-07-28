from typing import Dict, Optional
from pathlib import Path
import yaml

class ContextResolver:
    """
    Resolves and normalizes the 5 context dimensions from various sources:
    - user-provided dict
    - file metadata (if any)
    - default values (if allowed)
    """

    def __init__(self, defaults: Optional[Dict] = None):
        self.defaults = defaults or {}

    def resolve(self, provided: Dict, file_metadata: Optional[Dict] = None) -> Dict:
        """
        Merge user-provided context with file metadata and defaults.
        Returns a normalized dict with all 5 dimensions.
        """
        context = self.defaults.copy()

        # Merge file metadata if present
        if file_metadata and 'context' in file_metadata:
            context.update(file_metadata['context'])

        # Merge user-provided (highest priority)
        context.update(provided)

        # Ensure all 5 dimensions exist (if missing, leave empty for validator to catch)
        required = ["spatial", "temporal", "jurisdictional", "institutional", "operational"]
        for dim in required:
            if dim not in context:
                context[dim] = None

        return context
