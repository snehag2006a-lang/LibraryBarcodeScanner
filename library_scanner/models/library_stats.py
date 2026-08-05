"""Domain model for aggregate library statistics."""

from dataclasses import dataclass


@dataclass
class LibraryStats:
    """Counts shown on the dashboard."""

    total: int = 0
    available: int = 0
    issued: int = 0

    @classmethod
    def empty(cls):
        """Zeroed statistics, used when the database is unreachable."""
        return cls()

    def to_dict(self):
        return {
            "total": self.total,
            "available": self.available,
            "issued": self.issued,
        }
