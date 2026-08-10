from library_scanner.controllers.book_controller import dashboard_controller
from library_scanner.services.book_service import dashboard_service
from flask import Flask, render_template, request
import mysql.connector
import requests
import os
from dotenv import load_dotenv

load_dotenv()

All wiring lives in :func:`library_scanner.create_app`; this module only
starts the server.
"""

# MySQL Connection (used for Dashboard)
from configs.db import cursor


# ==========================
# THI-87 API Function
# ==========================
def get_book_from_api(isbn):
    API_BASE_URL = os.getenv("APP_API_URL")

    try:
        response = requests.get(
            f"{API_BASE_URL}/api/isbn/{isbn}",
            timeout=5
        )

        if response.status_code == 200:
            return response.json()
        else:
            return None

    except Exception as e:
        print("API Error:", e)
        return None


# ==========================
# Home Page
# ==========================
@app.route("/")
def home():
    return render_template("index.html")


# ==========================
# Scan Page
# ==========================
@app.route("/scan")
def scan():
    return render_template("scan.html")


# ==========================
# Result Page
# ==========================
@app.route("/result", methods=["GET", "POST"])
def result():

    if request.method == "POST":
        barcode = request.form.get("barcode")
    else:
        barcode = request.args.get("barcode")

    print("SCANNED BARCODE =", barcode)

    # Get Book from THI-87 API
    book = get_book_from_api(barcode)

    print("BOOK DATA =", book)

    return render_template(
        "result.html",
        book=book,
        barcode=barcode
    )


# ==========================
# Dashboard
# ==========================
@app.route("/dashboard")
def dashboard():
    return dashboard_controller()

# ==========================
# Run Flask
# ==========================
if __name__ == "__main__":
    app.run(debug=config.debug, host=config.host, port=config.port)
