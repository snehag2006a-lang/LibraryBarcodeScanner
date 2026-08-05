"""Business rules for looking up books by ISBN."""

import logging

from library_scanner.models import Book

logger = logging.getLogger(__name__)


class BookService:
    """Turns a scanned barcode into a :class:`Book`."""

    def __init__(self, isbn_api_client):
        self._client = isbn_api_client

    def lookup(self, isbn):
        """Resolve a book, or ``None`` when it cannot be found.

        Used by the scan result page, where a missing book must be reported to
        the user rather than substituted.
        """
        if not isbn:
            return None

        payload = self._client.fetch(isbn, timeout=self._client.lookup_timeout)
        book = Book.from_api_payload(payload, isbn=isbn)

        logger.debug("Lookup for %s resolved to %s", isbn, book)
        return book

    def lookup_with_fallback(self, isbn):
        """Resolve a book, falling back to sample data.

        Backs the public REST endpoint, which must always answer with a
        well-formed payload so that clients such as Postman can be exercised
        without the upstream API running.
        """
        payload = self._client.fetch(isbn, timeout=self._client.proxy_timeout)
        book = Book.from_api_payload(payload, isbn=isbn)

        if book is None:
            logger.info("Falling back to mock data for %s", isbn)
            return Book.mock_for(isbn)

        return book
