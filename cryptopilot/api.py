from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from cryptopilot.config import settings
from cryptopilot.services import get_status, get_events, startup
from cryptopilot.market_data import BinancePublicMarket
from cryptopilot.strategy import evaluate_symbol
from cryptopilot.paper import account,open_trade,close_trade
from cryptopilot.backtest import run_backtest

@asynccontextmanager
async def lifespan(app:FastAPI):
    startup()
    yield

app=FastAPI(title=settings.app_name,version="0.2.0",description="Public market analysis and paper trading only.",lifespan=lifespan)
market=BinancePublicMarket()

class PaperOpen(BaseModel):
    symbol:str=Field(default="BTC/USDT",pattern=r"^[A-Z0-9]+/[A-Z0-9]+$")
    risk_pct:float=Field(default=0.5,ge=0.1,le=1.0)
class PaperClose(BaseModel):
    trade_id:int=Field(gt=0)
    price:float=Field(gt=0)

@app.get("/")
def root(): return {"app":"CryptoPilot AI","dashboard_hint":"Open the Streamlit dashboard","docs":"/docs"}
@app.get("/health")
def health(): return {"status":"ok","service":"cryptopilot-api"}
@app.get("/api/v1/status")
def status(): return get_status()
@app.get("/api/v1/events")
def events(limit:int=20): return {"items":get_events(limit)}
@app.get("/api/v1/market/top")
def top(limit:int=20):
    try: return {"items":market.top_usdt(limit)}
    except Exception as e: raise HTTPException(502,f"Binance public data unavailable: {e}")
@app.get("/api/v1/market/{symbol:path}/analysis")
def analysis(symbol:str,timeframe:str="5m"):
    try: return evaluate_symbol(symbol,market.candles(symbol,timeframe,100))
    except Exception as e: raise HTTPException(502,str(e))
@app.get("/api/v1/paper/account")
def paper_account(): return account()
@app.post("/api/v1/paper/open")
def paper_open(body:PaperOpen):
    try:
        price=market.ticker(body.symbol)["last"]
        if not price: raise ValueError("Ticker price unavailable")
        return open_trade(body.symbol,float(price),body.risk_pct)
    except Exception as e: raise HTTPException(400,str(e))
@app.post("/api/v1/paper/close")
def paper_close(body:PaperClose):
    try: return close_trade(body.trade_id,body.price)
    except Exception as e: raise HTTPException(400,str(e))
@app.get("/api/v1/backtest/{symbol:path}")
def backtest(symbol:str,timeframe:str="1h"):
    try: return run_backtest(symbol,market.candles(symbol,timeframe,500))
    except Exception as e: raise HTTPException(502,str(e))
