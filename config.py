"""Application configuration.

All environment-specific values live here so that no layer below the
presentation layer has to know where its settings come from.  Values may be
overridden with environment variables, which keeps credentials out of source
control while preserving the previous local defaults.
"""

import os
from dataclasses import dataclass, field


def _env(name, default):
    value = os.environ.get(name)
    return value if value not in (None, "") else default


def _env_int(name, default):
    try:
        return int(_env(name, default))
    except (TypeError, ValueError):
        return default


@dataclass
class DatabaseConfig:
    """Connection settings for the MySQL library database."""

    host: str = "localhost"
    user: str = "root"
    password: str = "gadde_sneha@"
    database: str = "library_db"

    @classmethod
    def from_env(cls):
        return cls(
            host=_env("DB_HOST", cls.host),
            user=_env("DB_USER", cls.user),
            password=_env("DB_PASSWORD", cls.password),
            database=_env("DB_NAME", cls.database),
        )

    def as_connector_kwargs(self):
        return {
            "host": self.host,
            "user": self.user,
            "password": self.password,
            "database": self.database,
        }


@dataclass
class IsbnApiConfig:
    """Settings for the upstream THI-87 ISBN lookup API."""

    base_url: str = "http://localhost:5000"
    #: Timeout used when resolving a book for the result page.
    lookup_timeout: int = 5
    #: Timeout used when proxying the public REST endpoint.
    proxy_timeout: int = 3

    @classmethod
    def from_env(cls):
        return cls(
            base_url=_env("ISBN_API_BASE_URL", cls.base_url).rstrip("/"),
            lookup_timeout=_env_int("ISBN_API_TIMEOUT", cls.lookup_timeout),
            proxy_timeout=_env_int("ISBN_API_PROXY_TIMEOUT", cls.proxy_timeout),
        )


@dataclass
class Config:
    """Root configuration object handed to the application factory."""

    database: DatabaseConfig = field(default_factory=DatabaseConfig)
    isbn_api: IsbnApiConfig = field(default_factory=IsbnApiConfig)
    debug: bool = True
    host: str = "127.0.0.1"
    port: int = 5001

    @classmethod
    def from_env(cls):
        return cls(
            database=DatabaseConfig.from_env(),
            isbn_api=IsbnApiConfig.from_env(),
            debug=_env("FLASK_DEBUG", "1") not in ("0", "false", "False"),
            host=_env("FLASK_HOST", cls.host),
            port=_env_int("FLASK_PORT", cls.port),
        )
