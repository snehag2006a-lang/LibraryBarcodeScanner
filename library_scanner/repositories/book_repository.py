"""Repository for book-related database operations."""


class BookRepository:
    """Handles all database access for books."""

    def __init__(self, database):
        self._database = database

    def find_by_barcode(self, barcode):
        """Find a book by its barcode."""
        if not barcode:
            return None

        with self._database.cursor() as cursor:
            if cursor is None:
                return None

            cursor.execute(
                """
                SELECT id, barcode, title, author, available
                FROM books
                WHERE barcode = %s
                """,
                (barcode,),
            )

            return cursor.fetchone()

    def get_dashboard_stats(self):
        """Return total, available, and issued book counts."""

        with self._database.cursor() as cursor:
            if cursor is None:
                return {
                    "total": 0,
                    "available": 0,
                    "issued": 0,
                }

            cursor.execute("SELECT COUNT(*) AS total FROM books")
            total = cursor.fetchone()["total"]

            cursor.execute(
                "SELECT COUNT(*) AS available "
                "FROM books WHERE available = 1"
            )
            available = cursor.fetchone()["available"]

            cursor.execute(
                "SELECT COUNT(*) AS issued "
                "FROM books WHERE available = 0"
            )
            issued = cursor.fetchone()["issued"]

            return {
                "total": total,
                "available": available,
                "issued": issued,
            }

    def count_total(self):
        with self._database.cursor() as cursor:
            if cursor is None:
                return 0

            cursor.execute("SELECT COUNT(*) AS total FROM books")
            return cursor.fetchone()["total"]

    def count_available(self):
        with self._database.cursor() as cursor:
            if cursor is None:
                return 0

            cursor.execute(
                "SELECT COUNT(*) AS available "
                "FROM books WHERE available = 1"
            )
            return cursor.fetchone()["available"]

    def count_issued(self):
        with self._database.cursor() as cursor:
            if cursor is None:
                return 0

            cursor.execute(
                "SELECT COUNT(*) AS issued "
                "FROM books WHERE available = 0"
            )
            return cursor.fetchone()["issued"]