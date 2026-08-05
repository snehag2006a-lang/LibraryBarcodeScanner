"""Data access layer: everything that talks to the database."""

from library_scanner.repositories.book_repository import BookRepository
from library_scanner.repositories.database import Database

__all__ = ["BookRepository", "Database"]
