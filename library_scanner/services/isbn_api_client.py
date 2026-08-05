"""Gateway to the external THI-87 ISBN lookup API.

Isolating the HTTP details here means the services above never import
``requests``, and the upstream API can be swapped or stubbed in tests by
providing another object with the same ``fetch`` method.
"""

import logging

import requests

logger = logging.getLogger(__name__)


class IsbnApiClient:
    """Thin HTTP client for ``GET /api/isbn/{isbn}``."""

    def __init__(self, config):
        self._base_url = config.base_url.rstrip("/")
        self._lookup_timeout = config.lookup_timeout
        self._proxy_timeout = config.proxy_timeout

    @property
    def lookup_timeout(self):
        return self._lookup_timeout

    @property
    def proxy_timeout(self):
        return self._proxy_timeout

    def fetch(self, isbn, timeout=None):
        """Return the decoded JSON payload, or ``None`` on any failure.

        Network errors, non-200 responses and malformed JSON are all treated
        the same way by callers, so they are collapsed into ``None`` here.
        """
        url = "{}/api/isbn/{}".format(self._base_url, isbn)

        try:
            response = requests.get(url, timeout=timeout or self._lookup_timeout)
        except requests.RequestException as exc:
            logger.warning("ISBN API request failed for %s: %s", isbn, exc)
            return None

        if response.status_code != 200:
            logger.info(
                "ISBN API returned %s for %s", response.status_code, isbn
            )
            return None

        try:
            return response.json()
        except ValueError as exc:
            logger.warning("ISBN API returned invalid JSON for %s: %s", isbn, exc)
            return None
