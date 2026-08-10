"""Presentation layer: JSON REST endpoints."""

from flask import Blueprint, current_app, jsonify

from library_scanner.container import get_container

api_bp = Blueprint("api", __name__, url_prefix="/api")


@api_bp.route("/isbn/<isbn>")
def api_isbn(isbn):
    """Proxy the upstream ISBN lookup, falling back to sample data.

    Always answers 200 with a well-formed payload so the endpoint stays usable
    for local testing when the upstream API is not running.
    """
    book = get_container(current_app).book_service.lookup_with_fallback(isbn)
    return jsonify(book.to_dict())
