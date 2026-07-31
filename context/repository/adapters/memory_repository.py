from typing import Optional, List, Dict, Any
from context.manager.context_snapshot import ContextSnapshot
from ..context_repository import ContextRepository


class MemoryRepository(ContextRepository):
    def __init__(self):
        self._current: Dict[str, Dict[str, Any]] = {}  # context_id -> current context
        self._versions: Dict[str, Dict[str, ContextSnapshot]] = {}  # context_id -> {version: snapshot}
        self._archived: set = set()

    def save(self, context_id: str, context: Dict[str, Any], version: str = "1.0.0") -> None:
        self._current[context_id] = context

    def load(self, context_id: str) -> Optional[Dict[str, Any]]:
        return self._current.get(context_id)

    def update(self, context_id: str, context: Dict[str, Any], version: str) -> None:
        self._current[context_id] = context

    def delete(self, context_id: str) -> None:
        self._current.pop(context_id, None)
        self._versions.pop(context_id, None)
        self._archived.discard(context_id)

    def exists(self, context_id: str) -> bool:
        return context_id in self._current

    def list_versions(self, context_id: str) -> List[str]:
        return sorted(self._versions.get(context_id, {}).keys())

    def save_snapshot(self, snapshot: ContextSnapshot) -> None:
        if snapshot.context_id not in self._versions:
            self._versions[snapshot.context_id] = {}
        self._versions[snapshot.context_id][snapshot.version] = snapshot

    def load_snapshot(self, context_id: str, version: str) -> Optional[ContextSnapshot]:
        return self._versions.get(context_id, {}).get(version)

    def archive(self, context_id: str) -> None:
        self._archived.add(context_id)
