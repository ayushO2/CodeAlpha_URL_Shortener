# Simple URL Shortener

A beginner-friendly **Backend Development internship project** for **CodeAlpha**.

This project demonstrates how to build a simple REST API using **Python**, **Flask**, **SQLite**, and **Flask-SQLAlchemy**. It shortens long URLs into unique 6-character codes and redirects users when they visit the short link.

---

## Features

- Accept a long URL via JSON API
- Generate a unique 6-character short code
- Store original URL, short code, and created time in SQLite
- Redirect users to the original URL when visiting a short link
- Return existing short URL if the same long URL is submitted again (no duplicates)
- Validate URLs before storing
- Return proper JSON responses with error handling
- Simple web UI on the home page

---

## Tech Stack

| Technology        | Purpose                          |
|-------------------|----------------------------------|
| Python            | Programming language             |
| Flask             | Web framework                    |
| SQLite            | Lightweight file-based database  |
| Flask-SQLAlchemy  | Database ORM (Object Relational Mapping) |

---

## Project Structure

```
CodeAlpha_URL_Shortener/
│
├── app.py                 # Main Flask application and routes
├── models.py              # SQLAlchemy database models
├── config.py              # Application settings
├── requirements.txt       # Python dependencies
├── README.md              # Project documentation
├── database/              # SQLite database folder (auto-created)
│   └── urls.db            # Database file (created on first run)
│
└── templates/
    └── index.html         # Simple web UI for testing
```

---

## Prerequisites

- Python 3.8 or higher installed on your system
- pip (Python package installer)

Check your Python version:

```bash
python --version
```

---

## Installation

### 1. Navigate to the project folder

```bash
cd CodeAlpha_URL_Shortener
```

### 2. (Recommended) Create a virtual environment

**Windows:**

```bash
python -m venv venv
venv\Scripts\activate
```

**macOS / Linux:**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## How to Run

Start the Flask development server:

```bash
python app.py
```

You should see:

```
URL Shortener is running at http://127.0.0.1:5000
 * Running on http://127.0.0.1:5000
```

Open your browser and visit:

```
http://127.0.0.1:5000
```

The SQLite database file is created automatically inside the `database/` folder on first run.

---

## API Endpoints

| Method | Endpoint       | Description                              |
|--------|----------------|------------------------------------------|
| GET    | `/`            | Home page with a simple shortening form  |
| POST   | `/api/shorten` | Create or retrieve a short URL (JSON)    |
| GET    | `/<short_code>`| Redirect to the original long URL        |

---

## Postman Examples

### 1. Shorten a New URL

**Request**

- **Method:** `POST`
- **URL:** `http://127.0.0.1:5000/api/shorten`
- **Headers:**
  - `Content-Type: application/json`
- **Body (raw JSON):**

```json
{
    "url": "https://www.google.com/search?q=flask+python+tutorial"
}
```

**Response (201 Created)**

```json
{
    "success": true,
    "message": "Short URL created successfully.",
    "data": {
        "id": 1,
        "original_url": "https://www.google.com/search?q=flask+python+tutorial",
        "short_code": "aB3xY9",
        "short_url": "http://127.0.0.1:5000/aB3xY9",
        "created_at": "2026-06-28T10:30:00.123456Z"
    }
}
```

---

### 2. Shorten the Same URL Again (Duplicate)

**Request**

- **Method:** `POST`
- **URL:** `http://127.0.0.1:5000/api/shorten`
- **Headers:**
  - `Content-Type: application/json`
- **Body (raw JSON):**

```json
{
    "url": "https://www.google.com/search?q=flask+python+tutorial"
}
```

**Response (200 OK)**

```json
{
    "success": true,
    "message": "URL already exists. Returning existing short URL.",
    "data": {
        "id": 1,
        "original_url": "https://www.google.com/search?q=flask+python+tutorial",
        "short_code": "aB3xY9",
        "short_url": "http://127.0.0.1:5000/aB3xY9",
        "created_at": "2026-06-28T10:30:00.123456Z"
    }
}
```

---

### 3. Visit Short URL (Redirect)

**Request**

- **Method:** `GET`
- **URL:** `http://127.0.0.1:5000/aB3xY9`

**Response**

- **Status:** `302 Found`
- **Behavior:** Browser redirects to the original long URL

> In Postman, disable "Automatically follow redirects" to see the 302 response.

---

### 4. Invalid URL

**Request**

- **Method:** `POST`
- **URL:** `http://127.0.0.1:5000/api/shorten`
- **Headers:**
  - `Content-Type: application/json`
- **Body (raw JSON):**

```json
{
    "url": "not-a-valid-url"
}
```

**Response (400 Bad Request)**

```json
{
    "success": false,
    "message": "Invalid URL. Please provide a valid http or https URL."
}
```

---

### 5. Missing URL Field

**Request**

- **Method:** `POST`
- **URL:** `http://127.0.0.1:5000/api/shorten`
- **Headers:**
  - `Content-Type: application/json`
- **Body (raw JSON):**

```json
{}
```

**Response (400 Bad Request)**

```json
{
    "success": false,
    "message": "Missing 'url' field in request body"
}
```

---

### 6. Short Code Not Found

**Request**

- **Method:** `GET`
- **URL:** `http://127.0.0.1:5000/zzzzzz`

**Response (404 Not Found)**

```json
{
    "success": false,
    "message": "Short code 'zzzzzz' not found."
}
```

---

## cURL Examples

**Shorten a URL:**

```bash
curl -X POST http://127.0.0.1:5000/api/shorten ^
  -H "Content-Type: application/json" ^
  -d "{\"url\": \"https://www.example.com\"}"
```

> On macOS/Linux, replace `^` with `\` for line continuation.

**Follow a short link:**

```bash
curl -L http://127.0.0.1:5000/aB3xY9
```

---

## How It Works (For Beginners)

1. **User sends a long URL** to `POST /api/shorten`.
2. **Flask validates** the URL (must start with `http://` or `https://`).
3. **Database is checked** — if the URL already exists, the existing short link is returned.
4. **A new 6-character code** is generated randomly (letters + numbers).
5. **Data is saved** in SQLite using SQLAlchemy (`original_url`, `short_code`, `created_at`).
6. **JSON response** is sent back with the short URL.
7. **When someone visits** `http://127.0.0.1:5000/<short_code>`, Flask looks up the code and redirects to the original URL.

---

## Database Schema

**Table: `urls`**

| Column        | Type         | Description                    |
|---------------|--------------|--------------------------------|
| id            | Integer (PK) | Auto-increment primary key     |
| original_url  | String       | Full long URL (unique)         |
| short_code    | String(6)    | Unique short code              |
| created_at    | DateTime     | When the URL was shortened     |

---

## Error Handling

The API returns consistent JSON error responses:

| Status Code | When It Happens                          |
|-------------|------------------------------------------|
| 200         | URL already existed (duplicate request)  |
| 201         | New short URL created successfully       |
| 400         | Invalid or missing URL in request        |
| 404         | Short code or route not found            |
| 405         | Wrong HTTP method used                   |
| 500         | Unexpected server error                  |

---

## Learning Goals

After completing this project, you should understand:

- How to create a Flask web application
- How to define database models with SQLAlchemy
- How to create REST API endpoints
- How to validate user input
- How to return JSON responses
- How HTTP redirects work
- Basic error handling in Flask

---

## Author

**CodeAlpha Internship Project**

Built for learning backend development with Python and Flask.
