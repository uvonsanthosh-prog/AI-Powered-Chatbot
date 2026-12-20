import sqlite3
from pathlib import Path
from datetime import datetime, timezone

DB_PATH = Path(__file__).resolve().parent / "data" / "chat_history.db"

def get_connection():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection

def init_db():
    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS conversations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_message TEXT NOT NULL,
                bot_response TEXT NOT NULL,
                intent TEXT NOT NULL,
                confidence REAL NOT NULL,
                created_at TEXT NOT NULL
            )
        """)

def save_message(user_message, bot_response, intent, confidence):
    timestamp = datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")
    with get_connection() as connection:
        connection.execute("""
            INSERT INTO conversations
            (user_message, bot_response, intent, confidence, created_at)
            VALUES (?, ?, ?, ?, ?)
        """, (user_message, bot_response, intent, confidence, timestamp))

def get_recent_messages(limit=30):
    with get_connection() as connection:
        rows = connection.execute("""
            SELECT id, user_message, bot_response, intent, confidence, created_at
            FROM conversations ORDER BY id DESC LIMIT ?
        """, (limit,)).fetchall()
    return [dict(row) for row in rows]
