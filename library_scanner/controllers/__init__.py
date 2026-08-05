"""Presentation layer: Flask blueprints."""

from library_scanner.controllers.api_controller import api_bp
from library_scanner.controllers.web_controller import web_bp

#: Every blueprint the application factory should register.
BLUEPRINTS = (web_bp, api_bp)

__all__ = ["BLUEPRINTS", "api_bp", "web_bp"]
