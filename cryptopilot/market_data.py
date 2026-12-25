"""Read-only Kraken public spot market data adapter. No private endpoints or orders."""
import ccxt

class KrakenPublicMarket:
    def __init__(self):
        self.exchange = ccxt.kraken({"enableRateLimit": True, "options": {"defaultType": "spot"}})

    def ticker(self, symbol="BTC/USDT"):
        self.exchange.load_markets()
        if symbol not in self.exchange.markets:
            raise ValueError(f"{symbol} is not listed on Kraken spot. Choose a pair from the scanner.")
        t = self.exchange.fetch_ticker(symbol)
        return {"symbol": symbol, "last": t.get("last"), "percentage": t.get("percentage"),
                "quote_volume": t.get("quoteVolume"), "timestamp": t.get("timestamp")}

    def candles(self, symbol="BTC/USDT", timeframe="5m", limit=100):
        if timeframe not in {"1m","5m","15m","30m","1h","4h","1d"}:
            raise ValueError(f"Unsupported timeframe: {timeframe}")
        self.exchange.load_markets()
        if symbol not in self.exchange.markets:
            raise ValueError(f"{symbol} is not listed on Kraken spot. Choose a pair from the scanner.")
        return self.exchange.fetch_ohlcv(symbol, timeframe=timeframe, limit=max(30,min(limit,500)))

    def top_usdt(self, limit=20):
        self.exchange.load_markets()
        rows=[]
        for symbol,t in self.exchange.fetch_tickers().items():
            if symbol.endswith("/USDT") and t.get("quoteVolume"):
                rows.append({"symbol":symbol,"last":t.get("last"),"change_pct":t.get("percentage"),
                             "quote_volume":t.get("quoteVolume")})
        return sorted(rows,key=lambda x:x["quote_volume"] or 0,reverse=True)[:max(1,min(limit,50))]
