# 📚 Library Barcode Scanner

## Project Overview

The Library Barcode Scanner is a web-based application developed using Flask that enables users to search and retrieve book information by scanning or manually entering an ISBN barcode. The application integrates with the THI-87 ISBN Lookup API to fetch real-time book metadata from Open Library.

This project was developed as part of the THI internship to demonstrate API integration, barcode-based book lookup, environment-based configuration, and a maintainable software architecture using the Controller → Service → Repository design pattern.

---

# Objectives

- Develop a simple and efficient library barcode scanning system.
- Integrate with the THI-87 ISBN Lookup API.
- Display real-time book information from an external API.
- Provide an easy-to-use interface for librarians and users.
- Demonstrate REST API integration using Flask.
- Follow a clean and maintainable project architecture.

---

# Features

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
- ⚙️ Environment-based configuration using `.env`
- 🏗 Controller → Service → Repository architecture

---

# Technology Stack

## Frontend

- HTML5
- CSS3
- JavaScript

## Backend

- Python
- Flask

## Database

- MySQL

## API Integration

- THI-87 ISBN Lookup API
- Open Library API

## Libraries Used

- Flask
- Requests
- mysql-connector-python
- python-dotenv

## Development Tools

- Visual Studio Code
- Git
- GitHub
- Node.js (THI-87 Backend)

---

# Project Structure

```text
LibraryBarcodeScanner/
│
├── controllers/
│   └── book_controller.py
│
├── services/
│   └── book_service.py
│
├── repositories/
│   └── book_repository.py
│
├── configs/
│   ├── __init__.py
│   └── db.py
│
├── static/
│
├── templates/
│
├── app.py
├── .env.example
├── requirements.txt
├── README.md
└── .gitignore
```

---

# Architecture

```
User Request
      │
      ▼
 Flask Route
      │
      ▼
 Controller
      │
      ▼
  Service
      │
      ▼
 Repository
      │
      ▼
 MySQL Database
```

---

# How It Works

1. User opens the application.
2. User scans or manually enters an ISBN barcode.
3. Flask receives the ISBN.
4. The Service layer processes the request.
5. The application sends a request to the THI-87 ISBN Lookup API.
6. The API retrieves book details from Open Library.
7. The application displays the returned information.
8. If the ISBN is invalid or unavailable, the application displays **"Book Not Found."**

---

# API Endpoint Used

```
GET /api/isbn/{isbn}
```

### Example

```
GET /api/isbn/9780134685991
```

---

# Sample Response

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

# Installation

## Clone Repository

```bash
git clone <repository-url>
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Environment Variables

Create a `.env` file in the project root.

Example:

```env
APP_DB_HOST=localhost
APP_DB_NAME=library_db
APP_DB_ADMIN=your_username
APP_DB_PASSWORD=your_password
APP_API_URL=http://localhost:5000
```

> **Note:** Do not commit the `.env` file to GitHub. Use the provided `.env.example` as a template.

---

# Running the Application

Start the Flask application:

```bash
python app.py
```

Ensure the THI-87 backend API is running before using the barcode scanner feature.

---

# Future Enhancements

- QR Code support
- Webcam barcode scanning
- Book issue and return management
- User authentication
- Borrowing history
- Search history
- Export reports
- Enhanced Admin Dashboard
- Unit testing
- Logging support

---

# Learning Outcomes

Through this project, I gained practical experience in:

- Flask web development
- REST API integration
- HTTP requests
- JSON data handling
- MySQL database connectivity
- Environment variable configuration
- Controller → Service → Repository architecture
- Software modularization
- HTML, CSS, and JavaScript
- Git and GitHub version control
- Debugging and troubleshooting
- Full-stack application integration

---

# Author

Sneha
