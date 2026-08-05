# 📚 Library Barcode Scanner

## Project Overview

The Library Barcode Scanner is a web-based application developed using Flask that enables users to search and retrieve book information by scanning or entering an ISBN barcode. The application integrates with the THI-87 ISBN Lookup API to fetch real-time book metadata from Open Library.

This project was developed as part of the THI internship to demonstrate API integration, barcode-based book lookup, and web application development using Python and Flask.

---

## Objectives

- Develop a simple and efficient library barcode scanning system.
- Integrate with the THI-87 ISBN Lookup API.
- Display real-time book information from an external API.
- Provide an easy-to-use interface for librarians and users.
- Demonstrate REST API integration using Flask.

---

## Features

- 📷 Barcode scanning support
- ⌨️ Manual ISBN entry
- 🔍 Real-time ISBN lookup
- 📖 Displays book title
- 🏢 Displays publisher
- 📅 Displays publish date
- 📚 Displays edition
- 📄 Displays number of pages
- 🖼 Displays book cover image
- 🌐 Shows data source (Open Library)
- ❌ Displays "Book Not Found" for invalid ISBNs
- 📊 Dashboard showing library statistics

---

## Technology Stack

### Frontend
- HTML5
- CSS3
- JavaScript

### Backend
- Python
- Flask

### Database
- MySQL

### API Integration
- THI-87 ISBN Lookup API
- Open Library API

### Libraries Used
- Flask
- Requests
- mysql-connector-python

### Development Tools
- Visual Studio Code
- Git
- GitHub
- Node.js (for THI-87 backend)

---

> **Maintainers:** see [HANDOVER.md](HANDOVER.md) for known issues, setup
> actions, how to change database access, and how to add a feature.

---

## Architecture

The application follows a **three-layer architecture**. Each layer only talks
to the one directly beneath it, and plain domain models are passed between
them.

| Layer | Package | Responsibility |
|---|---|---|
| Presentation | `library_scanner/controllers/` | Flask blueprints — parse requests, render templates / JSON. No SQL, no HTTP clients, no business rules. |
| Business | `library_scanner/services/` | Use cases (book lookup, dashboard statistics) and the gateway to the external ISBN API. Framework-agnostic. |
| Data Access | `library_scanner/repositories/` | The only place that knows SQL and how to reach MySQL. |
| Domain models | `library_scanner/models/` | `Book`, `LibraryStats` — passed across layer boundaries. |

`library_scanner/container.py` is the composition root: it builds every
component once and hands it to the controllers, so any implementation can be
replaced (or stubbed in a test) without touching the layers above.

`library_scanner/__init__.py` exposes `create_app()`, an application factory,
so tests can create isolated instances with different configuration.

---

## Project Structure

```text
LibraryBarcodeScanner/
│
├── static/                          # frontend assets (unchanged)
│   ├── style.css
│   └── script.js
│
├── templates/                       # Jinja templates (unchanged)
│   ├── index.html
│   ├── scan.html
│   ├── result.html
│   └── dashboard.html
│
├── library_scanner/
│   ├── __init__.py                  # create_app() application factory
│   ├── container.py                 # composition root / dependency wiring
│   │
│   ├── controllers/                 # ── Presentation layer ──
│   │   ├── web_controller.py        #    /, /scan, /result, /dashboard
│   │   └── api_controller.py        #    /api/isbn/<isbn>
│   │
│   ├── services/                    # ── Business layer ──
│   │   ├── book_service.py          #    ISBN lookup use cases
│   │   ├── dashboard_service.py     #    statistics use case
│   │   └── isbn_api_client.py       #    external API gateway
│   │
│   ├── repositories/                # ── Data access layer ──
│   │   ├── database.py              #    lazy MySQL connection manager
│   │   └── book_repository.py       #    queries against `books`
│   │
│   └── models/                      # ── Domain models ──
│       ├── book.py
│       └── library_stats.py
│
├── app.py                           # entry point
├── config.py                        # configuration (env-var overridable)
├── database.py                      # deprecated shim → repositories.Database
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Configuration

Defaults match the original local setup; every value can be overridden with an
environment variable so credentials need not be committed.

| Variable | Default |
|---|---|
| `DB_HOST` / `DB_USER` / `DB_PASSWORD` / `DB_NAME` | `localhost` / `root` / *(local password)* / `library_db` |
| `ISBN_API_BASE_URL` | `http://localhost:5000` |
| `ISBN_API_TIMEOUT` | `5` |
| `ISBN_API_PROXY_TIMEOUT` | `3` |
| `FLASK_HOST` / `FLASK_PORT` / `FLASK_DEBUG` | `127.0.0.1` / `5001` / `1` |

---

## How It Works

1. User opens the application.
2. User scans or manually enters an ISBN barcode.
3. Flask receives the ISBN.
4. The application sends a request to the THI-87 ISBN Lookup API.
5. The API retrieves book details from Open Library.
6. Flask displays the returned information on the result page.
7. If the ISBN is invalid or unavailable, the application displays "Book Not Found."

---

## API Endpoint Used

```
GET /api/isbn/{isbn}
```

### Example

```
GET /api/isbn/9780134685991
```

---

## Sample Response

```json
{
  "title": "Effective Java",
  "publisher": "Addison-Wesley Professional",
  "publishDate": "December 27, 2017",
  "isbn13": "9780134685991",
  "pages": 416,
  "edition": "3rd Edition",
  "cover": "https://covers.openlibrary.org/...",
  "source": "Open Library"
}
```

---

## Installation

### Clone Repository

```bash
git clone <repository-url>
```

### Install Python Packages

```bash
pip install flask
pip install requests
pip install mysql-connector-python
```

### Run the Application

```bash
python app.py
```

Open the application in your browser:

```
http://127.0.0.1:5001
```

---

## Future Enhancements

- QR Code support
- Barcode scanner using webcam
- Book issue and return management
- User authentication
- Borrowing history
- Search history
- Export reports
- Admin dashboard improvements

---

## Learning Outcomes

Through this project, I gained practical experience in:

- Flask web development
- REST API integration
- HTTP GET requests
- JSON data handling
- MySQL database connectivity
- HTML, CSS, and JavaScript
- Git and GitHub version control
- Debugging and troubleshooting
- Full-stack application integration

---

## Author

**Sneha**
