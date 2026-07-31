"""
Repository factory – creates backend instances from configuration.
"""

from pathlib import Path
from typing import Optional
from .config import RepositoryConfig
from .context_repository import ContextRepository
from .adapters.memory_repository import MemoryRepository
from .adapters.sqlite_repository import SQLiteRepository


class RepositoryFactory:
    @staticmethod
    def create(config: RepositoryConfig, config_dir: Optional[Path] = None) -> ContextRepository:
        backend_name = config.default_backend
        backend_cfg = config.backends.get(backend_name)
        if not backend_cfg or not backend_cfg.enabled:
            raise ValueError(f"Backend '{backend_name}' is not enabled or not configured")

        class_name = backend_cfg.class_name
        kwargs = backend_cfg.kwargs.copy()

        # Resolve relative paths if needed
        if config_dir and "database" in kwargs:
            db_path = Path(kwargs["database"])
            if not db_path.is_absolute():
                kwargs["database"] = str(config_dir / db_path)

        # Instantiate the appropriate backend
        if class_name == "MemoryRepository":
            return MemoryRepository()
        elif class_name == "SQLiteRepository":
            db_path = kwargs.get("database", "repository/context.db")
            return SQLiteRepository(Path(db_path))
        elif class_name == "PostgreSQLRepository":
            # Stub – not implemented yet
            raise NotImplementedError("PostgreSQL adapter not implemented yet")
        elif class_name == "FilesystemRepository":
            # Stub – not implemented yet
            raise NotImplementedError("Filesystem adapter not implemented yet")
        else:
            raise ValueError(f"Unknown repository class: {class_name}")
