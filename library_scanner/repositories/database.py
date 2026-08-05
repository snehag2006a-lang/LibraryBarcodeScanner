"""MySQL connection management.

The original code opened a module-level connection at import time, which made
the whole application fail to import when MySQL was down and left the cursor
shared across requests.  ``Database`` connects lazily, reconnects when the
connection has dropped, and hands out short-lived cursors.
"""

import logging
from contextlib import contextmanager

import mysql.connector

logger = logging.getLogger(__name__)


class Database:
    """Lazy, self-healing MySQL connection holder."""

    def __init__(self, config):
        self._config = config
        self._connection = None

    # -- connection lifecycle ------------------------------------------------

    def connect(self):
        """Return a live connection, or ``None`` if the database is down."""
        if self._connection is not None:
            try:
                if self._connection.is_connected():
                    return self._connection
                self._connection.reconnect(attempts=1)
                return self._connection
            except mysql.connector.Error as exc:
                logger.warning("MySQL reconnect failed: %s", exc)
                self._connection = None

        try:
            self._connection = mysql.connector.connect(
                **self._config.as_connector_kwargs()
            )
        except mysql.connector.Error as exc:
            logger.error("MySQL connection error: %s", exc)
            self._connection = None

        return self._connection

    def is_available(self):
        return self.connect() is not None

    def close(self):
        if self._connection is not None:
            try:
                self._connection.close()
            except mysql.connector.Error as exc:
                logger.warning("Error closing MySQL connection: %s", exc)
            finally:
                self._connection = None

    # -- query helpers -------------------------------------------------------

    @contextmanager
    def cursor(self, dictionary=True):
        """Yield a cursor, or ``None`` when no connection can be established.

        The cursor is always closed, so results never leak between requests.
        """
        connection = self.connect()
        if connection is None:
            yield None
            return

        cur = connection.cursor(dictionary=dictionary)
        try:
            yield cur
        finally:
            try:
                cur.close()
            except mysql.connector.Error:
                pass

    def fetch_one(self, query, params=None):
        """Run a query and return its first row as a dict, or ``None``."""
        with self.cursor() as cur:
            if cur is None:
                return None
            try:
                cur.execute(query, params or ())
                return cur.fetchone()
            except mysql.connector.Error as exc:
                logger.error("Query failed (%s): %s", query, exc)
                return None
