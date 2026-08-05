"""Backwards-compatible database access.

Connection handling now lives in the data access layer
(:mod:`library_scanner.repositories.database`).  This module is kept so that
existing scripts importing ``db``/``cursor`` keep working; new code should use
``Database`` and ``BookRepository`` instead.
"""

from config import Config
from library_scanner.repositories import Database

#: Shared connection holder, connecting lazily on first use.
database = Database(Config.from_env().database)

#: Deprecated aliases preserved for older scripts.
db = database.connect()
cursor = db.cursor() if db is not None else None

__all__ = ["database", "db", "cursor"]
