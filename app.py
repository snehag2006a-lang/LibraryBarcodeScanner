"""Entry point.

All wiring lives in :func:`library_scanner.create_app`; this module only
starts the server.
"""

from config import Config
from library_scanner import create_app

config = Config.from_env()
app = create_app(config)


if __name__ == "__main__":
    app.run(debug=config.debug, host=config.host, port=config.port)
