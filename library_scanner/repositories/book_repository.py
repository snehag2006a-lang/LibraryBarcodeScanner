"""Data access for the ``books`` table.

This is the only place in the application that knows SQL.
"""


class BookRepository:
    """Reads book records and aggregates from MySQL."""

    def __init__(self, database):
        self._db = database

    def _count(self, query):
        row = self._db.fetch_one(query)
        if not row:
            return 0
        return int(row.get("value") or 0)

    def count_total(self):
        """Total number of books in the catalogue."""
        return self._count("SELECT COUNT(*) AS value FROM books")

    def count_available(self):
        """Books currently on the shelf."""
        return self._count("SELECT COUNT(*) AS value FROM books WHERE available=1")

    def count_issued(self):
        """Books currently lent out."""
        return self._count("SELECT COUNT(*) AS value FROM books WHERE available=0")
