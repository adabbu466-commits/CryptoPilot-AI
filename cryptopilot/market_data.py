import ccxt

class BinancePublicMarket:
    """Public Binance spot market data only. No credentials and no order methods."""
    def __init__(self):
        self.exchange=ccxt.binance({"enableRateLimit":True,"options":{"defaultType":"spot"}})
    def ticker(self,symbol:str="BTC/USDT")->dict:
        t=self.exchange.fetch_ticker(symbol)
        return {"symbol":symbol,"last":t.get("last"),"percentage":t.get("percentage"),
                "quote_volume":t.get("quoteVolume"),"timestamp":t.get("timestamp")}
    def candles(self,symbol:str="BTC/USDT",timeframe:str="5m",limit:int=100)->list:
        if timeframe not in {"1m","5m","15m","1h","4h","1d"}: raise ValueError("Unsupported timeframe")
        return self.exchange.fetch_ohlcv(symbol,timeframe=timeframe,limit=max(30,min(limit,500)))
    def top_usdt(self,limit:int=20)->list[dict]:
        tickers=self.exchange.fetch_tickers()
        rows=[]
        for symbol,t in tickers.items():
            if not symbol.endswith("/USDT") or not t.get("quoteVolume"): continue
            rows.append({"symbol":symbol,"last":t.get("last"),"change_pct":t.get("percentage"),
                         "quote_volume":t.get("quoteVolume")})
        return sorted(rows,key=lambda x:x["quote_volume"] or 0,reverse=True)[:max(1,min(limit,50))]
