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

## Project Structure

```text
LibraryBarcodeScanner/
│
├── static/
│   ├── style.css
│   └── ...
│
├── templates/
│   ├── index.html
│   ├── scan.html
│   ├── result.html
│   └── dashboard.html
│
├── app.py
├── database.py
├── config.py
├── requirements.txt
├── README.md
└── .gitignore
```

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
