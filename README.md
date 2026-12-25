# CryptoPilot AI

Free-first crypto market research and paper-trading dashboard. Public market data is sourced from Kraken Spot because the hosted app's Binance API requests returned HTTP 451 (restricted location).

## Open the dashboard
[CryptoPilot AI on Streamlit](https://adabbu466-commits-cryptopilot-ai-dashboardapp-u0lheq.streamlit.app/)

The app uses Kraken public market data and requires no exchange API key. Free hosting may sleep when idle; local SQLite storage is not durable across rebuilds or restarts.

## Features
- Kraken public Spot market data (read-only, no credentials)
- USDT market scanner and OHLCV candle analysis
- EMA 9/21 + RSI 14 rule-based signal classification
- Virtual paper portfolio (starts with 1,000 virtual USDT)
- Risk-limited position sizing and manual paper close
- Simplified historical backtest
- FastAPI market, paper and backtest endpoints

## Run locally
```bash
python -m pip install -r requirements.txt
python -m pip install -e .
streamlit run dashboard/app.py
```

## Safety and limitations
**Live trading is not implemented.** No exchange credentials, private account access, withdrawals, or live order endpoints are present. Paper positions are virtual. Only Kraken-listed pairs are available; not every Binance pair is listed. Signals are deterministic technical-rule analysis, not a trained predictive model. Backtests omit realistic slippage, latency and full market microstructure; results do not establish profitability.
