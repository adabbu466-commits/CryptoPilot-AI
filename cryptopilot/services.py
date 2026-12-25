from datetime import datetime, timezone
from cryptopilot.config import settings
from cryptopilot.database import initialize_database, record_event, recent_events

_started_at = datetime.now(timezone.utc).isoformat()

def startup() -> None:
    settings.validate()
    initialize_database()
    record_event("startup", "CryptoPilot AI foundation started in paper-only mode.")

def get_status() -> dict:
    return {
        "application": settings.app_name,
        "environment": settings.app_env,
        "status": "ok",
        "started_at": _started_at,
        "exchange": "binance",
        "market_type": settings.binance_market_type,
        "trading_mode": "paper",
        "live_trading_enabled": False,
        "milestone": 1,
    }

def get_events(limit: int = 20) -> list[dict]:
    return recent_events(limit)
