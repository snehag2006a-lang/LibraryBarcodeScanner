from flask import render_template
from library_scanner.services.book_service import dashboard_service

def dashboard_controller():
    stats = dashboard_service()

    return render_template(
        "dashboard.html",
        total=stats["total"],
        available=stats["available"],
        issued=stats["issued"]
    )