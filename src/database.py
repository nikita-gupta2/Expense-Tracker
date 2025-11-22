import sqlite3
import os

# Database will be created inside project root
DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "expenses.db")


def get_connection():
    """Return a SQLite connection object."""
    return sqlite3.connect(DB_PATH)


def create_tables():
    """Create the expenses table if it does not exist."""
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            category TEXT NOT NULL,
            description TEXT,
            amount REAL NOT NULL
        );
    """)

    conn.commit()
    conn.close()
