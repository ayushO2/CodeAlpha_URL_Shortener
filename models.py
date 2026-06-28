"""
Database models for the URL Shortener.

SQLAlchemy models define how data is stored in the SQLite database.
Each class below represents one database table.
"""

from datetime import datetime

from flask_sqlalchemy import SQLAlchemy

# db object connects Flask to the database
# It is initialized here and linked to the app inside app.py
db = SQLAlchemy()


class URL(db.Model):
    """
    Represents one shortened URL stored in the database.

    Table columns:
        id           - Auto-increment primary key
        original_url - The full long URL entered by the user
        short_code   - Unique 6-character code used in the short link
        created_at   - Timestamp when the URL was first shortened
    """

    __tablename__ = "urls"

    id = db.Column(db.Integer, primary_key=True)
    original_url = db.Column(db.String(2048), nullable=False, unique=True)
    short_code = db.Column(db.String(6), nullable=False, unique=True, index=True)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

    def to_dict(self, base_url):
        """
        Convert this record into a JSON-friendly dictionary.

        Args:
            base_url: The server's base URL (e.g. http://127.0.0.1:5000)
        """
        return {
            "id": self.id,
            "original_url": self.original_url,
            "short_code": self.short_code,
            "short_url": f"{base_url}/{self.short_code}",
            "created_at": self.created_at.isoformat() + "Z",
        }

    def __repr__(self):
        return f"<URL {self.short_code} -> {self.original_url[:30]}...>"
