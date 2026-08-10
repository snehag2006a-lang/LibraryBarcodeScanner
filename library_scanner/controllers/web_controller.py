"""Presentation layer: HTML pages.

Controllers only translate between HTTP and the service layer.  They contain
no SQL, no HTTP client calls and no business rules.
"""

from flask import Blueprint, current_app, render_template, request

from library_scanner.container import get_container

web_bp = Blueprint("web", __name__)


def _services():
    return get_container(current_app)


@web_bp.route("/")
def home():
    """Landing page."""
    return render_template("index.html")


@web_bp.route("/scan")
def scan():
    """Camera / manual barcode entry page."""
    return render_template("scan.html")


@web_bp.route("/result", methods=["GET", "POST"])
def result():
    """Show the details of a scanned book."""
    if request.method == "POST":
        barcode = request.form.get("barcode")
    else:
        barcode = request.args.get("barcode")

    book = _services().book_service.lookup(barcode)

    return render_template(
        "result.html",
        book=book.to_dict() if book else None,
        barcode=barcode,
    )


@web_bp.route("/dashboard")
def dashboard():
    """Library statistics overview."""
    stats = _services().dashboard_service.get_statistics()

    return render_template(
        "dashboard.html",
        total=stats.total,
        available=stats.available,
        issued=stats.issued,
    )
