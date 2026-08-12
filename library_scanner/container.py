"""Composition root.

Wires the three layers together in one place, so controllers can ask for a
service without knowing how it is built.  Swapping a repository or stubbing
the API client for tests only requires constructing a different container.
"""

from library_scanner.repositories import BookRepository, Database
from library_scanner.services import BookService, DashboardService, IsbnApiClient


class Container:
    """Holds the application's singletons for a given configuration."""

    def __init__(self, config):
        self.config = config

        # Data access layer
        self.database = Database(config.database)
        self.book_repository = BookRepository(self.database)

        # Business layer
        self.isbn_api_client = IsbnApiClient(config.isbn_api)
        self.book_service = BookService(
        self.isbn_api_client,
        self.book_repository
        )
        self.dashboard_service = DashboardService(self.book_repository)

    def shutdown(self):
        self.database.close()


def get_container(app):
    """Fetch the container attached to a Flask application."""
    return app.extensions["container"]
