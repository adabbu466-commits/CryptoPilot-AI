# CryptoPilot AI

Free-first Binance Spot market research and paper-trading dashboard.

## Deploy the browser dashboard
1. Open the [Streamlit Community Cloud deployment page](https://share.streamlit.io/deploy?repository=adabbu466-commits%2FCryptoPilot-AI&branch=main&mainModule=dashboard%2Fapp.py).
2. Sign in with GitHub if prompted and approve repository access.
3. Confirm **Main file path** is `dashboard/app.py`, then select **Deploy**.

The hosting provider requires the repository owner to authorize deployment; this final authorization cannot be performed by a GitHub code commit. Free hosting can sleep when idle and its local SQLite storage is not durable across rebuilds/restarts.

## Current capabilities
- Public Binance Spot market data (no API key)
- USDT market scanner and OHLCV candle analysis
- EMA 9/21 + RSI 14 rule-based signal classification
- Virtual paper portfolio (starts with 1,000 USDT)
- Risk-limited position sizing, stop/target levels, manual paper close
- Simplified historical backtest
- FastAPI status/market/paper/backtest endpoints
- Streamlit dashboard suitable for mobile browsers

## Run locally / Codespaces
```bash
python -m pip install -r requirements.txt
python -m pip install -e .
streamlit run dashboard/app.py
```
Optional API: `python -m cryptopilot` (API port 8000). Dashboard: port 8501.

## API endpoints
- `GET /health`
- `GET /api/v1/market/top`
- `GET /api/v1/market/BTC/USDT/analysis?timeframe=5m`
- `GET /api/v1/paper/account`
- `POST /api/v1/paper/open` with `{"symbol":"BTC/USDT","risk_pct":0.5}`
- `POST /api/v1/paper/close` with `{"trade_id":1,"price":65000}`
- `GET /api/v1/backtest/BTC/USDT?timeframe=1h`

## Tests
GitHub Actions runs dependency installation and pytest on every push to main. The latest run passed.

## Safety
**Live trading is not implemented.** This app has no exchange API key support and no real order placement. Paper positions are virtual. Signals are deterministic technical-rule analysis, not a trained predictive model. The simplified backtest omits realistic slippage, latency, and full market microstructure; results do not establish profitability. Do not treat them as investment advice.
