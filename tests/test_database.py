from cryptopilot import database
from types import SimpleNamespace

def test_database_initialization_and_event(tmp_path, monkeypatch):
    db_path = tmp_path / "test.db"
    monkeypatch.setattr(database, "settings", SimpleNamespace(database_path=str(db_path)))
    database.initialize_database()
    database.record_event("test", "hello")
    events = database.recent_events(5)
    assert events[0]["event_type"] == "test"
    assert events[0]["message"] == "hello"
