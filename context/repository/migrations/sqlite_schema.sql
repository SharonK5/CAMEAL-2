-- Contexts table (current state)
CREATE TABLE contexts (
    context_id TEXT PRIMARY KEY,
    current_version TEXT NOT NULL,
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL,
    archived INTEGER DEFAULT 0,
    metadata TEXT
);

-- Snapshots (immutable versions)
CREATE TABLE snapshots (
    context_id TEXT,
    version TEXT,
    timestamp TEXT NOT NULL,
    checksum TEXT,
    context TEXT NOT NULL,
    provenance TEXT,
    confidence REAL,
    metadata TEXT,
    PRIMARY KEY (context_id, version)
);

-- Version history (metadata)
CREATE TABLE versions (
    context_id TEXT,
    version TEXT,
    parent_version TEXT,
    created_at TEXT NOT NULL,
    created_by TEXT,
    change_summary TEXT,
    PRIMARY KEY (context_id, version)
);
