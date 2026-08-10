"""Library Barcode Scanner.

A three-layer Flask application:

* ``controllers`` - presentation layer (HTTP in, HTML/JSON out)
* ``services``    - business layer (use cases, external API gateway)
* ``repositories``- data access layer (MySQL)

``models`` holds the plain domain objects passed between them.
"""

import logging
import os

from flask import Flask

from config import Config
from library_scanner.container import Container
from library_scanner.controllers import BLUEPRINTS

#: Templates and static assets stay at the project root so the frontend is
#: untouched by the package layout.
_PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def create_app(config=None):
    """Application factory.

    Building the app through a factory (rather than at import time) lets tests
    spin up an isolated instance with a different configuration.
    """
    config = config or Config.from_env()

    logging.basicConfig(
        level=logging.DEBUG if config.debug else logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    )

    app = Flask(
        __name__,
        template_folder=os.path.join(_PROJECT_ROOT, "templates"),
        static_folder=os.path.join(_PROJECT_ROOT, "static"),
    )
    app.config["APP_CONFIG"] = config

    container = Container(config)
    app.extensions["container"] = container

    for blueprint in BLUEPRINTS:
        app.register_blueprint(blueprint)

    return app


__all__ = ["create_app"]
