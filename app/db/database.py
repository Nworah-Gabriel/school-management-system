"""SQLite database access.

Uses Python's built-in ``sqlite3`` so the entire database is a single file
(``school.db``) with no external service to install or configure.
"""

import sqlite3
from contextlib import contextmanager
from typing import Iterator

from app.core.config import settings


def get_connection() -> sqlite3.Connection:
    """Open a connection with row-by-name access and FK enforcement."""
    conn = sqlite3.connect(settings.DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn


@contextmanager
def get_db() -> Iterator[sqlite3.Connection]:
    """Transactional context manager: commit on success, rollback on error."""
    conn = get_connection()
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def init_db() -> None:
    """Create the students table if it does not already exist."""
    with get_db() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS students (
                id            INTEGER PRIMARY KEY AUTOINCREMENT,
                full_name     TEXT    NOT NULL,
                age           INTEGER NOT NULL CHECK (age > 0 AND age < 150),
                student_class TEXT    NOT NULL,
                gender        TEXT    NOT NULL,
                created_at    TEXT    NOT NULL DEFAULT (datetime('now')),
                updated_at    TEXT    NOT NULL DEFAULT (datetime('now'))
            );
            """
        )
