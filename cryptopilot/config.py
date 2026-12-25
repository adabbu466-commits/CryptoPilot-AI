from dataclasses import dataclass
import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

@dataclass(frozen=True)
class Settings:
    app_name: str = os.getenv("APP_NAME", "CryptoPilot AI")
    app_env: str = os.getenv("APP_ENV", "development")
    host: str = os.getenv("HOST", "0.0.0.0")
    port: int = int(os.getenv("PORT", "8000"))
    database_path: str = os.getenv("DATABASE_PATH", "data/cryptopilot.db")
    trading_mode: str = os.getenv("TRADING_MODE", "paper").lower()
    live_trading_enabled: bool = os.getenv("LIVE_TRADING_ENABLED", "false").lower() == "true"
    binance_market_type: str = os.getenv("BINANCE_MARKET_TYPE", "spot").lower()

    def validate(self) -> None:
        if self.trading_mode != "paper":
            raise ValueError("Milestone 1 supports paper mode only.")
        if self.live_trading_enabled:
            raise ValueError("Live trading is not available in Milestone 1.")
        if self.binance_market_type != "spot":
            raise ValueError("Milestone 1 currently targets Binance Spot public market data.")

    def prepare_paths(self) -> None:
        Path(self.database_path).parent.mkdir(parents=True, exist_ok=True)

settings = Settings()
settings.validate()
