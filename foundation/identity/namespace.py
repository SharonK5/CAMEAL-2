"""
Foundation — Namespace Management
Logical grouping for identifiers.
"""
from dataclasses import dataclass

@dataclass
class Namespace:
    """Logical grouping for identifiers."""
    prefix: str
    separator: str = ":"

    def format(self, identifier: str) -> str:
        """Format an identifier with the namespace prefix."""
        return f"{self.prefix}{self.separator}{identifier}"

    def extract(self, qualified_id: str) -> str:
        """Extract the local identifier from a qualified ID."""
        if qualified_id.startswith(f"{self.prefix}{self.separator}"):
            return qualified_id[len(self.prefix) + len(self.separator):]
        return qualified_id
