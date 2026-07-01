import os
import sqlite3
from datetime import datetime, timezone
from pathlib import Path


DB_PATH = Path(os.getenv("SHORTNEKO_DB", Path(__file__).resolve().parents[1] / "data" / "shortneko.db"))


def get_connection():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def init_db():
    with get_connection() as connection:
        connection.execute(
            '''
            CREATE TABLE IF NOT EXISTS links (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                code TEXT NOT NULL UNIQUE,
                original_url TEXT NOT NULL,
                clicks INTEGER NOT NULL DEFAULT 0,
                created_at TEXT NOT NULL
            )
            '''
        )


def create_link(code: str, original_url: str):
    created_at = datetime.now(timezone.utc).isoformat()
    with get_connection() as connection:
        connection.execute(
            "INSERT INTO links (code, original_url, created_at) VALUES (?, ?, ?)",
            (code, original_url, created_at),
        )
    return get_link(code)


def get_link(code: str):
    with get_connection() as connection:
        row = connection.execute("SELECT * FROM links WHERE code = ?", (code,)).fetchone()
        return dict(row) if row else None


def list_links():
    with get_connection() as connection:
        rows = connection.execute("SELECT * FROM links ORDER BY id DESC LIMIT 50").fetchall()
        return [dict(row) for row in rows]


def increment_clicks(code: str):
    with get_connection() as connection:
        connection.execute("UPDATE links SET clicks = clicks + 1 WHERE code = ?", (code,))
    return get_link(code)
