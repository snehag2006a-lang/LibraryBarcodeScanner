"""Business logic for book lookup."""


class BookService:
    """Handles book-related application logic."""

    def __init__(self, isbn_api_client, book_repository):
        self._isbn_api_client = isbn_api_client
        self._book_repository = book_repository

    def lookup(self, isbn):
        """Look up a book locally first, then use the ISBN API."""

        if not isbn:
            return None

        # 1. Check local MySQL database first
        local_book = self._book_repository.find_by_barcode(isbn)

        if local_book:
            return local_book

        # 2. If not found locally, try THI-87 API
        return self._isbn_api_client.fetch(isbn)