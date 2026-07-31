context/
├── repository/
│   ├── __init__.py
│   ├── context_repository.py
│   ├── repository_service.py
│   ├── adapters/
│   │   ├── __init__.py
│   │   ├── memory_repository.py
│   │   ├── sqlite_repository.py
│   │   └── postgres_repository.py (stub)
│   ├── models/
│   │   ├── __init__.py
│   │   ├── context_record.py
│   │   ├── snapshot_record.py
│   │   └── version_record.py
│   ├── serializers/
│   │   ├── __init__.py
│   │   ├── context_serializer.py
│   │   └── snapshot_serializer.py
│   └── migrations/
│       ├── __init__.py
│       └── sqlite_schema.sql
