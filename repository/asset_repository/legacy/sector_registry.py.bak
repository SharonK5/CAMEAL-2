# repository/foundation/sector_registry.py
"""
Registry for sector configurations.
"""

from typing import Dict, Optional, List
from .sector import SectorConfig
from .exceptions import SectorNotFoundError


class SectorRegistry:
    """Central registry for sector configurations."""

    _sectors: Dict[str, SectorConfig] = {}

    @classmethod
    def register(cls, sector: SectorConfig) -> None:
        """Register a sector configuration."""
        cls._sectors[sector.name] = sector

    @classmethod
    def get(cls, name: str) -> Optional[SectorConfig]:
        """Retrieve a sector by name."""
        return cls._sectors.get(name)

    @classmethod
    def require(cls, name: str) -> SectorConfig:
        """Retrieve a sector, raising if not found."""
        sector = cls.get(name)
        if sector is None:
            raise SectorNotFoundError(f"Sector '{name}' not found")
        return sector

    @classmethod
    def list_sectors(cls) -> List[str]:
        """List all registered sector names."""
        return list(cls._sectors.keys())

    @classmethod
    def clear(cls) -> None:
        """Clear all registered sectors (for testing)."""
        cls._sectors.clear()
