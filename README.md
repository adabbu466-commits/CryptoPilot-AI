# CryptoPilot AI

A free-first, Android-friendly crypto research and paper-trading foundation for Binance.

**Milestone 1 is a safe project foundation only:** configuration, health checks, SQLite event storage, FastAPI status API, Streamlit dashboard, tests, and GitHub Codespaces setup.

> Live trading is deliberately disabled. This milestone does not place orders or request trading permissions.

## Features
- Python 3.11+ project layout
- Environment-based configuration with safe defaults
- SQLite database initialization and event log
- FastAPI health/status endpoints
- Streamlit dashboard
- Optional public Binance connectivity check (read-only market data)
- Automated tests and GitHub Actions CI
- GitHub Codespaces browser-based development configuration

## Start in GitHub Codespaces
1. Open **Code → Codespaces → Create codespace on main**.
2. In the terminal run:
   ```bash
   bash scripts/setup.sh
   ```
3. Start the API: `python -m cryptopilot`
4. In another terminal start the dashboard: `streamlit run dashboard/app.py`
5. Open forwarded port 8000 for API docs and 8501 for dashboard.

## Optional Binance public market-data check
No API key is needed:
```bash
python scripts/check_binance_public.py
```
This checks public exchange metadata and BTC/USDT ticker only. It does not access balances or place orders.

## Configuration
Copy `.env.example` to `.env` if needed. Never commit `.env`, API keys, or secrets. Do not enable withdrawals on exchange keys. Milestone 1 does not use private keys.

## Safety boundaries
- `TRADING_MODE=paper` is the only supported mode in this milestone.
- `LIVE_TRADING_ENABLED=false` is enforced in configuration.
- No order placement method exists in this milestone.
- Backtests and paper results do not guarantee future performance.

## Milestones
1. Foundation (this release)
2. Public Binance market-data scanner and candle storage
3. Strategy engine and deterministic risk checks
4. Backtesting and paper execution simulator
5. Telegram notifications and monitoring
6. Binance demo/test environment adapter, separately validated
7. Optional live execution only after extensive testing and explicit opt-in
