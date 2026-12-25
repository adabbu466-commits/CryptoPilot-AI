import sqlite3
from cryptopilot.config import settings

def connect() -> sqlite3.Connection:
    settings.prepare_paths()
    connection = sqlite3.connect(settings.database_path)
    connection.row_factory = sqlite3.Row
    return connection

def initialize_database() -> None:
    with connect() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS system_events (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                event_type TEXT NOT NULL,
                message TEXT NOT NULL,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
        """)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS application_state (
                key TEXT PRIMARY KEY,
                value TEXT NOT NULL,
                updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
        """)
        conn.execute("INSERT OR REPLACE INTO application_state(key, value) VALUES (?, ?)", ("trading_mode", "paper"))
        conn.execute("INSERT OR REPLACE INTO application_state(key, value) VALUES (?, ?)", ("live_trading_enabled", "false"))

def record_event(event_type: str, message: str) -> None:
    with connect() as conn:
        conn.execute("INSERT INTO system_events(event_type, message) VALUES (?, ?)", (event_type, message))

def recent_events(limit: int = 20) -> list[dict]:
    with connect() as conn:
        rows = conn.execute(
            "SELECT id, event_type, message, created_at FROM system_events ORDER BY id DESC LIMIT ?",
            (max(1, min(limit, 100)),),
        ).fetchall()
    return [dict(row) for row in rows]
