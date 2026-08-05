"""Business rules for the library dashboard."""

import logging

from library_scanner.models import LibraryStats

logger = logging.getLogger(__name__)


class DashboardService:
    """Aggregates catalogue counts for display."""

    def __init__(self, book_repository):
        self._repo = book_repository

    def get_statistics(self):
        """Return catalogue counts, or zeros when the database is unavailable."""
        try:
            return LibraryStats(
                total=self._repo.count_total(),
                available=self._repo.count_available(),
                issued=self._repo.count_issued(),
            )
        except Exception as exc:  # pragma: no cover - defensive
            logger.error("Could not build dashboard statistics: %s", exc)
            return LibraryStats.empty()
