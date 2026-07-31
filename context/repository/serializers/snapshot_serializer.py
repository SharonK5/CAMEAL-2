import json
from context.manager.context_snapshot import ContextSnapshot


class SnapshotSerializer:
    @staticmethod
    def serialize(snapshot: ContextSnapshot) -> str:
        """Serialize a ContextSnapshot to JSON."""
        return json.dumps(snapshot.to_dict(), default=str, indent=2)

    @staticmethod
    def deserialize(data: str) -> ContextSnapshot:
        """Deserialize JSON to a ContextSnapshot."""
        d = json.loads(data)
        return ContextSnapshot(
            context_id=d["context_id"],
            context=d["context"],
            snapshot_id=d.get("snapshot_id"),
            created_at=d.get("created_at"),
            version=d.get("version", "1.0.0"),
            parent_snapshot_id=d.get("parent_snapshot_id"),
            metadata=d.get("metadata", {}),
            checksum=d.get("checksum"),
        )
