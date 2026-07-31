import sqlite3
import json
from pathlib import Path
from typing import Optional, List, Dict, Any
from context.manager.context_snapshot import ContextSnapshot
from ..context_repository import ContextRepository
from ..serializers.context_serializer import ContextSerializer
from ..serializers.snapshot_serializer import SnapshotSerializer


class SQLiteRepository(ContextRepository):
    def __init__(self, db_path: Path):
        self.db_path = db_path
        self._init_db()

    def _init_db(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        # Create tables
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS contexts (
                context_id TEXT PRIMARY KEY,
                current_version TEXT NOT NULL,
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL,
                archived INTEGER DEFAULT 0,
                metadata TEXT
            )
        """)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS snapshots (
                context_id TEXT,
                version TEXT,
                timestamp TEXT NOT NULL,
                checksum TEXT,
                context TEXT NOT NULL,
                provenance TEXT,
                confidence REAL,
                metadata TEXT,
                PRIMARY KEY (context_id, version)
            )
        """)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS versions (
                context_id TEXT,
                version TEXT,
                parent_version TEXT,
                created_at TEXT NOT NULL,
                created_by TEXT,
                change_summary TEXT,
                PRIMARY KEY (context_id, version)
            )
        """)
        conn.commit()
        conn.close()

    def _get_conn(self):
        return sqlite3.connect(self.db_path)

    def save(self, context_id: str, context: Dict[str, Any], version: str = "1.0.0") -> None:
        conn = self._get_conn()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT OR REPLACE INTO contexts (context_id, current_version, created_at, updated_at, archived, metadata) VALUES (?, ?, ?, ?, ?, ?)",
            (context_id, version, context.get("created_at", ""), context.get("updated_at", ""), 0, json.dumps(context.get("metadata", {})))
        )
        conn.commit()
        conn.close()

    def load(self, context_id: str) -> Optional[Dict[str, Any]]:
        conn = self._get_conn()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM contexts WHERE context_id = ?", (context_id,))
        row = cursor.fetchone()
        conn.close()
        if not row:
            return None
        # Load the latest snapshot for this context
        snap = self.load_snapshot(context_id, row[1])
        return snap.context if snap else None

    def update(self, context_id: str, context: Dict[str, Any], version: str) -> None:
        conn = self._get_conn()
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE contexts SET current_version = ?, updated_at = ?, metadata = ? WHERE context_id = ?",
            (version, context.get("updated_at", ""), json.dumps(context.get("metadata", {})), context_id)
        )
        conn.commit()
        conn.close()

    def delete(self, context_id: str) -> None:
        conn = self._get_conn()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM contexts WHERE context_id = ?", (context_id,))
        cursor.execute("DELETE FROM snapshots WHERE context_id = ?", (context_id,))
        cursor.execute("DELETE FROM versions WHERE context_id = ?", (context_id,))
        conn.commit()
        conn.close()

    def exists(self, context_id: str) -> bool:
        conn = self._get_conn()
        cursor = conn.cursor()
        cursor.execute("SELECT 1 FROM contexts WHERE context_id = ?", (context_id,))
        exists = cursor.fetchone() is not None
        conn.close()
        return exists

    def list_versions(self, context_id: str) -> List[str]:
        conn = self._get_conn()
        cursor = conn.cursor()
        cursor.execute("SELECT version FROM snapshots WHERE context_id = ? ORDER BY version", (context_id,))
        rows = cursor.fetchall()
        conn.close()
        return [r[0] for r in rows]

    def save_snapshot(self, snapshot: ContextSnapshot) -> None:
        conn = self._get_conn()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT OR REPLACE INTO snapshots (context_id, version, timestamp, checksum, context, provenance, confidence, metadata) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
            (
                snapshot.context_id,
                snapshot.version,
                snapshot.created_at,
                snapshot.checksum,
                ContextSerializer.serialize(snapshot.context),
                json.dumps(snapshot.metadata.get("provenance", {})),
                snapshot.context.get("confidence", 1.0),
                json.dumps(snapshot.metadata)
            )
        )
        conn.commit()
        conn.close()

    def load_snapshot(self, context_id: str, version: str) -> Optional[ContextSnapshot]:
        conn = self._get_conn()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM snapshots WHERE context_id = ? AND version = ?", (context_id, version))
        row = cursor.fetchone()
        conn.close()
        if not row:
            return None
        return ContextSnapshot(
            context_id=row[0],
            context=ContextSerializer.deserialize(row[4]),
            snapshot_id="",  # not stored; could be derived
            created_at=row[2],
            version=row[1],
            parent_snapshot_id=None,
            metadata=json.loads(row[7] or "{}"),
            checksum=row[3],
        )

    def archive(self, context_id: str) -> None:
        conn = self._get_conn()
        cursor = conn.cursor()
        cursor.execute("UPDATE contexts SET archived = 1 WHERE context_id = ?", (context_id,))
        conn.commit()
        conn.close()
