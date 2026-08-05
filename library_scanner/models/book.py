"""Domain model for a book."""

from dataclasses import dataclass
from typing import Optional


@dataclass
class Book:
    """A book as returned by the ISBN lookup API.

    Field names are snake_case internally; :meth:`to_dict` converts them back
    to the camelCase keys the templates and the REST endpoint already use, so
    the presentation layer is unaffected by this model.
    """

    isbn13: str
    title: Optional[str] = None
    publisher: Optional[str] = None
    publish_date: Optional[str] = None
    pages: Optional[int] = None
    edition: Optional[str] = None
    cover: Optional[str] = None
    source: Optional[str] = None

    @classmethod
    def from_api_payload(cls, payload, isbn=None):
        """Build a book from a raw API response, or ``None`` if unusable."""
        if not isinstance(payload, dict):
            return None

        return cls(
            isbn13=payload.get("isbn13") or isbn or "",
            title=payload.get("title"),
            publisher=payload.get("publisher"),
            publish_date=payload.get("publishDate"),
            pages=payload.get("pages"),
            edition=payload.get("edition"),
            cover=payload.get("cover"),
            source=payload.get("source"),
        )

    @classmethod
    def mock_for(cls, isbn):
        """Sample record served when the upstream API is unreachable.

        Keeps local testing (Postman, offline development) working exactly as
        it did before.
        """
        return cls(
            isbn13=isbn,
            title="Sample Book",
            publisher="Sample Publisher",
            publish_date="2020-01-01",
            pages=123,
            edition="1st Edition",
            cover="",
            source="Mock",
        )

    def to_dict(self):
        """Serialise using the public camelCase contract."""
        return {
            "title": self.title,
            "publisher": self.publisher,
            "publishDate": self.publish_date,
            "isbn13": self.isbn13,
            "pages": self.pages,
            "edition": self.edition,
            "cover": self.cover,
            "source": self.source,
        }
