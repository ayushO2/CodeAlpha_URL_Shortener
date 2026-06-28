"""
Application configuration settings.

This file stores simple settings used by the Flask app.
Values are hardcoded here for easy learning (no .env files).
"""

import os

# Base directory of this project (where app.py lives)
BASE_DIR = os.path.abspath(os.path.dirname(__file__))

# Folder where the SQLite database file will be stored
DATABASE_DIR = os.path.join(BASE_DIR, "database")

# Full path to the SQLite database file
DATABASE_PATH = os.path.join(DATABASE_DIR, "urls.db")

# Flask-SQLAlchemy connection string
# SQLite uses a file on disk instead of a separate database server
SQLALCHEMY_DATABASE_URI = f"sqlite:///{DATABASE_PATH}"

# Disable modification tracking to save memory (not needed for this project)
SQLALCHEMY_TRACK_MODIFICATIONS = False

# Secret key is required by Flask for sessions (minimal use here)
SECRET_KEY = "codealpha-url-shortener-secret-key"

# Length of the generated short code (e.g. "aB3xY9")
SHORT_CODE_LENGTH = 6
