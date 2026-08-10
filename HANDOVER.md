# Handover Guide

Practical notes for whoever maintains this project next. Read this alongside
[README.md](README.md), which covers what the app *does*; this file covers how
to *work on it*.

---

## 1. The one rule that keeps this codebase maintainable

Each layer may only call the layer below it. Nothing calls upward.

```
controllers/   →  services/   →  repositories/  →  MySQL
(HTTP only)       (use cases)    (SQL only)

                  services/isbn_api_client.py  →  external ISBN API
```

Concretely, that means:

- **No SQL outside `repositories/`.** If you find yourself writing `SELECT` in
  a controller or service, add a repository method instead.
- **No `requests` outside `services/isbn_api_client.py`.** All outbound HTTP
  goes through that gateway.
- **No `flask` imports inside `services/` or `repositories/`.** Those layers
  must stay usable from a script, a test, or a future CLI. If a service needs
  something from the request, the controller passes it in as an argument.
- **Controllers hold no logic.** They read the request, call one service
  method, and render. If a controller grows an `if` that isn't about HTTP, that
  logic belongs in a service.

Models (`models/`) are plain dataclasses and may be imported by any layer.

---

## 2. Known discrepancies and open issues

Nothing here blocks the app from running — it starts and serves all routes as
delivered. These are the things a new maintainer will trip over.

### Pre-existing (inherited, not introduced by the restructure)

| # | Issue | Impact | Fix |
|---|---|---|---|
| 1 | **Database credentials are committed to source.** `config.py` carries a real-looking MySQL password as its default. | The password is in git history and cannot be removed by editing the file. | Rotate the password, then set `DB_PASSWORD` via environment (see §4). Treat the old one as compromised. |
| 2 | **`ISBN_API_BASE_URL` defaults to port 5000; this app runs on 5001.** | `/result` shows "Book Not Found" for every scan unless the separate THI-87 Node service is running on port 5000. | Start the THI-87 service, or point `ISBN_API_BASE_URL` at whatever host actually serves `/api/isbn/{isbn}`. |
| 3 | **The committed `requirements.txt` reads `reque`, not `requests`.** A corrected copy exists in the working tree but was never committed. | `pip install -r requirements.txt` fails on a clean clone. | Commit the working-tree fix. Verify with a fresh clone before handover. |
| 4 | **No dependency versions are pinned.** | A future `pip install` can pull a breaking major release. | Pin them (§3, action 2). Tested against Flask 3.1.3, mysql-connector-python 26.7.0, Python 3.11.9. |
| 5 | **The `books` table schema is not in the repo.** | The dashboard silently reports 0/0/0 against an empty or missing database, and a new developer has no way to recreate it. | Use the DDL in §5, or export the real schema from the production database. |
| 6 | **`static/script.js` is empty**; the scanner JavaScript is inlined in `templates/scan.html`. | Harmless, but misleading — the file looks like it should contain something. | Either move the inline script into it or delete the file. |
| 7 | **Debug mode is on by default** (`FLASK_DEBUG` defaults to `1`). | Flask's debugger allows arbitrary code execution. Must never be on for a deployment. | Set `FLASK_DEBUG=0` outside development. |

### Introduced by the restructure

| # | Issue | Impact | Fix |
|---|---|---|---|
| 8 | **One MySQL connection is shared across all request threads.** `Database` now hands out a fresh cursor per query (an improvement — the original shared a single module-level cursor), but the underlying connection object is still shared, and `mysql-connector` connections are not thread-safe. | Under concurrent dashboard requests this can raise errors or interleave results. Not reachable today with a single-user local app, but it will surface under real load. | Swap `Database.connect()` for `mysql.connector.pooling.MySQLConnectionPool`. This is a change to one file — see §4. |
| 9 | **`database.py` is a deprecated shim.** It still opens a connection at import time and exposes `db` / `cursor` for older scripts. Nothing in the application imports it. | Importing it attempts a database connection as a side effect. | Confirm no external scripts import it, then delete the file. |
| 10 | **`config.py` and `library_scanner/` are imported as top-level modules.** The project root must be the working directory (or on `PYTHONPATH`). | `python app.py` from the project root works. Running from elsewhere fails with `ModuleNotFoundError`. | Fine as-is for this scale. If it becomes a problem, add a `pyproject.toml` and install with `pip install -e .`. |
| 11 | **There are no automated tests.** The restructure was verified manually through Flask's test client. | Regressions won't be caught. | See §7 — the layered structure makes tests cheap to add, and this is the highest-value next task. |

---

## 3. Required human actions before this runs elsewhere

Work through these in order. Items 1–4 are needed to get the app running at
all; 5–7 are needed before anyone calls it production.

1. **Install dependencies and confirm the `requests` fix is committed.**
   ```bash
   python -m venv venv
   venv\Scripts\activate          # Windows;  source venv/bin/activate on macOS/Linux
   pip install -r requirements.txt
   ```
   If this fails on a package named `reque`, apply issue #3 above.

2. **Pin the dependency versions** so the next install is reproducible:
   ```text
   Flask==3.1.3
   mysql-connector-python==26.7.0
   requests==2.32.3
   ```

3. **Create the MySQL database and the `books` table** (§5), and confirm the
   MySQL user can actually reach it. The app degrades silently to 0/0/0 when it
   can't connect — check the application log for `MySQL connection error`
   rather than trusting the dashboard.

4. **Set the environment variables** (§4). At minimum `DB_PASSWORD` and
   `ISBN_API_BASE_URL`.

5. **Rotate the committed database password** (issue #1). Do this even if the
   repository is private — it is in the git history permanently.

6. **Start the THI-87 ISBN service**, or repoint `ISBN_API_BASE_URL`.
   Without it every lookup returns "Book Not Found" (issue #2). Confirm with:
   ```bash
   curl http://localhost:5000/api/isbn/9780134685991
   ```

7. **For any real deployment:** set `FLASK_DEBUG=0`, run behind a production
   WSGI server rather than Flask's built-in one, and address the shared
   connection (issue #8):
   ```bash
   pip install waitress
   waitress-serve --port=5001 app:app     # run from the project root
   ```

---

## 4. Changing database access

Everything about how the app reaches MySQL lives in exactly two files.

### Changing credentials, host, or database name — no code change

`config.py` reads environment variables and falls back to the old local
defaults. Set these instead of editing code:

| Variable | Default | Meaning |
|---|---|---|
| `DB_HOST` | `localhost` | MySQL server hostname |
| `DB_USER` | `root` | MySQL username |
| `DB_PASSWORD` | *(committed local password)* | MySQL password |
| `DB_NAME` | `library_db` | Database name |

```powershell
# Windows PowerShell
$env:DB_HOST = "db.internal"
$env:DB_USER = "library_app"
$env:DB_PASSWORD = "<the rotated password>"
python app.py
```

```bash
# macOS / Linux
export DB_HOST=db.internal
export DB_USER=library_app
export DB_PASSWORD='<the rotated password>'
python app.py
```

For a permanent local setup, use a `.env` file (already git-ignored) with
`python-dotenv`, or set the variables in your service manager / container
configuration.

### Adding a connection option (port, SSL, charset, timeout)

Add a field to `DatabaseConfig` in `config.py`, read it in `from_env()`, and
include it in `as_connector_kwargs()`. Nothing else changes — that dict is
passed straight to `mysql.connector.connect()`.

```python
@dataclass
class DatabaseConfig:
    ...
    port: int = 3306

    @classmethod
    def from_env(cls):
        return cls(..., port=_env_int("DB_PORT", cls.port))

    def as_connector_kwargs(self):
        return {..., "port": self.port}
```

### Switching to connection pooling (recommended — fixes issue #8)

Only `library_scanner/repositories/database.py` changes. Replace the body of
`connect()` with a pool:

```python
from mysql.connector import pooling

class Database:
    def __init__(self, config):
        self._config = config
        self._pool = pooling.MySQLConnectionPool(
            pool_name="library_pool",
            pool_size=5,
            **config.as_connector_kwargs(),
        )

    def connect(self):
        try:
            return self._pool.get_connection()
        except mysql.connector.Error as exc:
            logger.error("MySQL connection error: %s", exc)
            return None
```

`cursor()` must then return the connection to the pool in its `finally` block.
No service, controller, or repository needs to be touched — that is the point
of the layering.

### Switching to a different database entirely (PostgreSQL, SQLite, an ORM)

Rewrite `repositories/database.py` and adjust the SQL in
`repositories/book_repository.py`. `BookRepository`'s method names and return
types are the contract; as long as `count_total()` still returns an `int`, the
services and controllers above are unaffected.

---

## 5. Database schema

The `books` table is not defined anywhere in the repository. The queries in
`book_repository.py` require at least the following. **This is inferred from
the code, not exported from the real database** — if a populated database
exists, prefer `mysqldump --no-data library_db` over this.

```sql
CREATE DATABASE IF NOT EXISTS library_db;
USE library_db;

CREATE TABLE IF NOT EXISTS books (
    id          INT AUTO_INCREMENT PRIMARY KEY,
    isbn13      VARCHAR(13) UNIQUE,
    title       VARCHAR(255),
    publisher   VARCHAR(255),
    publish_date VARCHAR(64),
    pages       INT,
    edition     VARCHAR(64),
    cover       VARCHAR(512),
    source      VARCHAR(64),
    -- 1 = on the shelf, 0 = issued. The dashboard counts on this exact encoding.
    available   TINYINT(1) NOT NULL DEFAULT 1
);
```

Only the `available` column is load-bearing today; the rest anticipates the
persistence work described in §6.

---

## 6. How to add a feature

Always build from the bottom up: repository → service → controller → template.
Each step is testable before you start the next, so you never debug three
layers at once.

### Worked example: "save every scanned book to the database"

**Step 1 — Data access.** Add the method to
`library_scanner/repositories/book_repository.py`. SQL goes nowhere else.

```python
def save(self, book):
    """Insert a book, or update it if the ISBN is already present."""
    self._db.execute(
        """
        INSERT INTO books (isbn13, title, publisher, publish_date,
                           pages, edition, cover, source)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        ON DUPLICATE KEY UPDATE title=VALUES(title), publisher=VALUES(publisher)
        """,
        (book.isbn13, book.title, book.publisher, book.publish_date,
         book.pages, book.edition, book.cover, book.source),
    )
```

`Database` currently exposes only `fetch_one`; add a matching `execute()`
helper next to it that commits and handles `mysql.connector.Error` the same
way.

**Step 2 — Business layer.** Wire the rule into
`library_scanner/services/book_service.py`. This is where "we save on
successful lookup" is decided.

```python
class BookService:
    def __init__(self, isbn_api_client, book_repository=None):
        self._client = isbn_api_client
        self._repo = book_repository

    def lookup(self, isbn):
        ...
        book = Book.from_api_payload(payload, isbn=isbn)
        if book and self._repo:
            self._repo.save(book)      # persistence failure must not break lookup
        return book
```

**Step 3 — Wiring.** Give the service its new dependency in
`library_scanner/container.py`:

```python
self.book_service = BookService(self.isbn_api_client, self.book_repository)
```

**Step 4 — Presentation.** Nothing to do here — `/result` already calls
`lookup()`. That is the payoff of the layering: a persistence feature needed no
controller or template change at all.

### Adding a new page

1. Add a service method for the use case (`services/`).
2. Add a route to `controllers/web_controller.py` that calls it and renders.
3. Add the template to `templates/`.

Blueprints are registered automatically from the `BLUEPRINTS` tuple in
`controllers/__init__.py`, so a new *controller module* needs one line there.
A new *route* in an existing controller needs nothing.

### Adding a new REST endpoint

Add it to `controllers/api_controller.py`. The `api` blueprint is mounted at
`/api`, so `@api_bp.route("/books")` serves `/api/books`. Return
`jsonify(model.to_dict())` — keep serialisation in the model, not the
controller.

### Adding a second external API

Create a new gateway in `services/` modelled on `isbn_api_client.py`, add its
settings to `config.py` as a new dataclass, and construct it in `container.py`.
Do not add `requests` calls to an existing service.

### Natural next features, in rough order of value

| Feature | Where the work lands |
|---|---|
| Persist scanned books | `BookRepository.save`, `BookService.lookup` |
| Search / list stored books | new repository query + service method + route + template |
| Issue & return books | `BookRepository.set_availability`, new `LendingService` |
| Scan history | new `ScanRepository` + `scan_history` table |
| User authentication | Flask-Login in a new `AuthController`; keep session handling out of services |
| Export reports (CSV/PDF) | new `ReportService` reading through existing repositories |
| Caching ISBN lookups | wrap `IsbnApiClient` in a caching decorator — no other layer changes |

---

## 7. Testing

There are no tests yet, and adding them is the highest-value next task. The
layering makes them cheap because every dependency is injected through
`Container`.

**Services** need no database and no network — pass a stub:

```python
class StubClient:
    lookup_timeout = 5
    proxy_timeout = 3
    def fetch(self, isbn, timeout=None):
        return {"title": "Effective Java", "isbn13": isbn}

def test_lookup_returns_book():
    service = BookService(StubClient())
    assert service.lookup("9780134685991").title == "Effective Java"
```

**Controllers** use Flask's test client against a container with stubs
swapped in:

```python
app = create_app(Config.from_env())
get_container(app).book_service._client = StubClient()
assert app.test_client().post("/result", data={"barcode": "123"}).status_code == 200
```

**Repositories** are the only part needing a real MySQL instance; keep those
tests separate so the rest of the suite runs offline.

Recommended: `pip install pytest`, put tests in `tests/`, run with `pytest`.

---

## 8. Quick verification after any change

Run this from the project root. It exercises every route without needing MySQL
or the upstream API, and should print `200` for all five:

```bash
python -c "
from library_scanner import create_app
c = create_app().test_client()
for url in ['/', '/scan', '/dashboard', '/api/isbn/9780134685991', '/result?barcode=123']:
    print(url, c.get(url).status_code)
"
```

Expected without external services running: all `200`, with `/result` showing
"Book Not Found", `/dashboard` showing 0/0/0, and `/api/isbn/...` returning
mock data. Those three fallbacks are deliberate — see issues #2 and #5.
