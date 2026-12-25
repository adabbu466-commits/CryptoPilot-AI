"""Read-only Binance public market-data helper. No credentials or order methods."""
import ccxt

def fetch_exchange_status() -> dict:
    exchange = ccxt.binance({"enableRateLimit": True})
    markets = exchange.load_markets()
    ticker = exchange.fetch_ticker("BTC/USDT")
    return {
        "exchange": "binance",
        "market_count": len(markets),
        "symbol": "BTC/USDT",
        "last_price": ticker.get("last"),
        "read_only": True,
    }
