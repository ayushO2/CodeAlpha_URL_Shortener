"""
Simple URL Shortener - Main Flask Application

This is the entry point of the project.
Run this file to start the web server.

Routes:
    GET  /              - Home page with a simple form
    POST /api/shorten   - Create or return a short URL (JSON)
    GET  /<short_code>  - Redirect to the original long URL
"""

import os
import random
import string
from urllib.parse import urlparse

from flask import Flask, jsonify, redirect, render_template, request

import config
from models import URL, db

# Create the Flask application
app = Flask(__name__)

# Load settings from config.py
app.config.from_object(config)

# Connect SQLAlchemy to the Flask app
db.init_app(app)


def init_database():
    """
    Create the database folder and tables if they do not exist yet.

    Called once when the application starts.
    """
    os.makedirs(config.DATABASE_DIR, exist_ok=True)

    with app.app_context():
        db.create_all()


def get_base_url():
    """
    Build the base URL of the server (used to form short links).

    Example: http://127.0.0.1:5000
    """
    return request.host_url.rstrip("/")


def is_valid_url(url):
    """
    Check whether a string is a valid HTTP or HTTPS URL.

    A valid URL must have:
        - A scheme of http or https
        - A network location (domain name), e.g. google.com

    Args:
        url: The URL string to validate

    Returns:
        True if valid, False otherwise
    """
    if not url or not isinstance(url, str):
        return False

    url = url.strip()

    try:
        result = urlparse(url)
    except ValueError:
        return False

    # Scheme must be http or https
    if result.scheme not in ("http", "https"):
        return False

    # Must contain a domain (netloc), e.g. "www.example.com"
    if not result.netloc:
        return False

    return True


def generate_unique_short_code():
    """
    Generate a random 6-character code that is not already in the database.

    Uses letters (a-z, A-Z) and digits (0-9).
    Retries if a collision occurs (very unlikely with 6 characters).
    """
    characters = string.ascii_letters + string.digits

    while True:
        code = "".join(random.choices(characters, k=config.SHORT_CODE_LENGTH))

        # Check if this code is already used
        existing = URL.query.filter_by(short_code=code).first()
        if existing is None:
            return code


@app.route("/")
def home():
    """Serve the home page with a simple URL shortening form."""
    return render_template("index.html")


@app.route("/api/shorten", methods=["POST"])
def shorten_url():
    """
    Accept a long URL and return a short URL.

    Request body (JSON):
        { "url": "https://www.example.com/some/long/path" }

    Success response (201 or 200):
        {
            "success": true,
            "message": "...",
            "data": { ... }
        }

    Error response (400):
        {
            "success": false,
            "message": "Invalid URL provided"
        }
    """
    # Read JSON data from the request body
    data = request.get_json(silent=True)

    if not data or "url" not in data:
        return (
            jsonify(
                {
                    "success": False,
                    "message": "Missing 'url' field in request body",
                }
            ),
            400,
        )

    original_url = data["url"].strip()

    # Validate the URL before storing
    if not is_valid_url(original_url):
        return (
            jsonify(
                {
                    "success": False,
                    "message": "Invalid URL. Please provide a valid http or https URL.",
                }
            ),
            400,
        )

    # If the same URL was shortened before, return the existing short link
    existing_url = URL.query.filter_by(original_url=original_url).first()

    if existing_url:
        return (
            jsonify(
                {
                    "success": True,
                    "message": "URL already exists. Returning existing short URL.",
                    "data": existing_url.to_dict(get_base_url()),
                }
            ),
            200,
        )

    # Create a new short URL record
    short_code = generate_unique_short_code()

    new_url = URL(original_url=original_url, short_code=short_code)

    db.session.add(new_url)
    db.session.commit()

    return (
        jsonify(
            {
                "success": True,
                "message": "Short URL created successfully.",
                "data": new_url.to_dict(get_base_url()),
            }
        ),
        201,
    )


@app.route("/<short_code>")
def redirect_to_url(short_code):
    """
    Redirect the user to the original long URL when they visit a short link.

    Example: http://127.0.0.1:5000/aB3xY9  ->  redirects to the original URL

    Returns 404 JSON if the short code is not found.
    """
    url_record = URL.query.filter_by(short_code=short_code).first()

    if url_record is None:
        return (
            jsonify(
                {
                    "success": False,
                    "message": f"Short code '{short_code}' not found.",
                }
            ),
            404,
        )

    # HTTP 302 redirect sends the browser to the original URL
    return redirect(url_record.original_url, code=302)


@app.errorhandler(404)
def not_found(error):
    """Handle pages/routes that do not exist."""
    return (
        jsonify(
            {
                "success": False,
                "message": "The requested resource was not found.",
            }
        ),
        404,
    )


@app.errorhandler(405)
def method_not_allowed(error):
    """Handle requests using the wrong HTTP method (e.g. GET on POST-only route)."""
    return (
        jsonify(
            {
                "success": False,
                "message": "Method not allowed for this endpoint.",
            }
        ),
        405,
    )


@app.errorhandler(500)
def internal_error(error):
    """Handle unexpected server errors."""
    db.session.rollback()
    return (
        jsonify(
            {
                "success": False,
                "message": "An internal server error occurred.",
            }
        ),
        500,
    )


# Start the server when this file is run directly: python app.py
if __name__ == "__main__":
    init_database()
    print("URL Shortener is running at http://127.0.0.1:5000")
    app.run(host="127.0.0.1", port=5000)
