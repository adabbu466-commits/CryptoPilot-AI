# CryptoPilot AI

Free-first Binance Spot market research and paper-trading dashboard.

## Current capabilities
- Public Binance Spot market data (no API key)
- USDT market scanner and OHLCV candle analysis
- EMA 9/21 + RSI 14 rule-based signal classification
- Virtual paper portfolio (starts at 1,000 USDT)
- Risk-limited position sizing, stop/target levels, manual paper close
- Simplified historical backtest
- FastAPI status/market/paper/backtest endpoints
- Streamlit mobile-friendly dashboard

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

## Deployment
A Render blueprint is included. Free instances may sleep and local disk is ephemeral; paper account data can reset on redeploy/restart. For a persistent account database, attach a persistent disk or use a managed database. Public dashboard deployment still requires the account owner to authorize the GitHub repository in the hosting provider.

## Safety
**Live trading is not implemented.** This app has no exchange API key support and no real order placement. Paper positions are virtual. The signal rules and simplified backtest omit realistic slippage, latency, and full market microstructure; they do not establish profitability. Do not treat them as investment advice.
