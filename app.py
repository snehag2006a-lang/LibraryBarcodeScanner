from flask import Flask, render_template, request
import mysql.connector
import requests

app = Flask(__name__)

# MySQL Connection (used for Dashboard)
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="gadde_sneha@",
    database="library_db"
)

cursor = db.cursor(dictionary=True)


# ==========================
# THI-87 API Function
# ==========================
def get_book_from_api(isbn):
    API_BASE_URL = "http://localhost:5000"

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

    cursor.execute("SELECT COUNT(*) AS total FROM books")
    total = cursor.fetchone()["total"]

    cursor.execute("SELECT COUNT(*) AS available FROM books WHERE available=1")
    available = cursor.fetchone()["available"]

    cursor.execute("SELECT COUNT(*) AS issued FROM books WHERE available=0")
    issued = cursor.fetchone()["issued"]

    return render_template(
        "dashboard.html",
        total=total,
        available=available,
        issued=issued
    )


# ==========================
# Run Flask
# ==========================
if __name__ == "__main__":
    app.run(debug=True, port=5001)