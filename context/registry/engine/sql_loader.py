"""
context/registry/engine/sql_loader.py

SQL Registry Loader

Loads CAMEAL context registries from a relational database.

Schema (logical)

registries
----------
id
name
version
description
metadata_json

registry_entries
----------------
id
registry_id
canonical_name
entry_type
active
parent
metadata_json

registry_aliases
----------------
id
entry_id
alias

registry_identifiers
--------------------
id
entry_id
identifier_type
identifier_value
"""

from __future__ import annotations

import json
from typing import Any, Dict

from sqlalchemy import text
from sqlalchemy.engine import Engine

from .loader import RegistryLoader


class RegistryDatabaseError(Exception):
    """Raised when registry database operations fail."""


class SQLRegistryLoader(RegistryLoader):
    """
    Loads registry definitions from SQL.

    Parameters
    ----------
    engine : sqlalchemy.Engine
        SQLAlchemy engine instance.
    """

    def __init__(self, engine: Engine):
        self.engine = engine

    # -----------------------------------------------------------------

    def load(self) -> Dict[str, Dict[str, Any]]:

        registries: Dict[str, Dict[str, Any]] = {}

        with self.engine.connect() as conn:

            registry_rows = conn.execute(
                text(
                    """
                    SELECT
                        id,
                        name,
                        version,
                        description,
                        metadata_json
                    FROM registries
                    """
                )
            ).mappings()

            for registry in registry_rows:

                entries = self._load_entries(
                    conn,
                    registry["id"]
                )

                registries[registry["name"]] = {

                    "version": registry["version"],

                    "description": registry["description"],

                    "metadata": self._json(
                        registry["metadata_json"]
                    ),

                    "registry": entries,
                }

        return registries

    # -----------------------------------------------------------------

    def _load_entries(
        self,
        conn,
        registry_id,
    ):

        registry = {}

        rows = conn.execute(
            text(
                """
                SELECT
                    id,
                    canonical_name,
                    entry_type,
                    active,
                    parent,
                    metadata_json
                FROM registry_entries
                WHERE registry_id = :registry_id
                """
            ),
            {"registry_id": registry_id},
        ).mappings()

        for row in rows:

            registry[row["canonical_name"]] = {

                "type": row["entry_type"],

                "active": row["active"],

                "parent": row["parent"],

                "aliases": self._aliases(
                    conn,
                    row["id"],
                ),

                "identifiers": self._identifiers(
                    conn,
                    row["id"],
                ),

                "metadata": self._json(
                    row["metadata_json"]
                ),
            }

        return registry

    # -----------------------------------------------------------------

    def _aliases(
        self,
        conn,
        entry_id,
    ):

        rows = conn.execute(
            text(
                """
                SELECT alias
                FROM registry_aliases
                WHERE entry_id=:id
                """
            ),
            {"id": entry_id},
        )

        return [r.alias for r in rows]

    # -----------------------------------------------------------------

    def _identifiers(
        self,
        conn,
        entry_id,
    ):

        rows = conn.execute(
            text(
                """
                SELECT
                    identifier_type,
                    identifier_value
                FROM registry_identifiers
                WHERE entry_id=:id
                """
            ),
            {"id": entry_id},
        )

        identifiers = {}

        for r in rows:

            identifiers[r.identifier_type] = (
                r.identifier_value
            )

        return identifiers

    # -----------------------------------------------------------------

    @staticmethod
    def _json(value):

        if value is None:
            return {}

        if isinstance(value, dict):
            return value

        return json.loads(value)

    # -----------------------------------------------------------------

    def registry_exists(self, name: str) -> bool:

        with self.engine.connect() as conn:

            result = conn.execute(
                text(
                    """
                    SELECT COUNT(*)
                    FROM registries
                    WHERE name=:name
                    """
                ),
                {"name": name},
            ).scalar()

        return result > 0

    # -----------------------------------------------------------------

    def available_registries(self):

        with self.engine.connect() as conn:

            rows = conn.execute(
                text(
                    """
                    SELECT name
                    FROM registries
                    ORDER BY name
                    """
                )
            )

            return [r.name for r in rows]

    # -----------------------------------------------------------------

    def reload(self):
        """
        SQL-backed registries are always read from the database.
        This method simply reloads all registries.
        """
        return self.load()
