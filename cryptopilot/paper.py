import sqlite3
from cryptopilot.config import settings
from cryptopilot.risk import position_size

STARTING_CASH=1000.0

def _db():
    settings.prepare_paths()
    con=sqlite3.connect(settings.database_path); con.row_factory=sqlite3.Row
    con.execute("""CREATE TABLE IF NOT EXISTS paper_account(
        id INTEGER PRIMARY KEY CHECK(id=1), cash REAL NOT NULL, realized_pnl REAL NOT NULL DEFAULT 0)""")
    con.execute("""CREATE TABLE IF NOT EXISTS paper_trades(
        id INTEGER PRIMARY KEY AUTOINCREMENT, symbol TEXT NOT NULL, side TEXT NOT NULL,
        quantity REAL NOT NULL, entry REAL NOT NULL, stop REAL NOT NULL, target REAL NOT NULL,
        status TEXT NOT NULL DEFAULT 'OPEN', exit REAL, pnl REAL, created_at TEXT DEFAULT CURRENT_TIMESTAMP,
        closed_at TEXT)""")
    con.execute("INSERT OR IGNORE INTO paper_account(id,cash,realized_pnl) VALUES(1,?,0)",(STARTING_CASH,))
    return con

def account():
    with _db() as c:
        a=dict(c.execute("SELECT * FROM paper_account WHERE id=1").fetchone())
        trades=[dict(x) for x in c.execute("SELECT * FROM paper_trades ORDER BY id DESC LIMIT 100").fetchall()]
    unrealized=sum((float(t["entry"])*0 for t in trades if t["status"]=="OPEN"))
    return {"starting_cash":STARTING_CASH,**a,"unrealized_pnl":unrealized,"trades":trades}

def open_trade(symbol:str,price:float,risk_pct:float=0.5):
    if price<=0: raise ValueError("Price must be positive")
    with _db() as c:
        open_count=c.execute("SELECT COUNT(*) FROM paper_trades WHERE status='OPEN'").fetchone()[0]
        if open_count>=3: raise ValueError("Maximum 3 open paper positions reached")
        cash=float(c.execute("SELECT cash FROM paper_account WHERE id=1").fetchone()[0])
        stop=price*0.99; target=price*1.02
        sizing=position_size(cash,price,stop,risk_pct)
        cost=sizing["notional"]
        if cost>cash: raise ValueError("Insufficient paper cash")
        c.execute("UPDATE paper_account SET cash=cash-? WHERE id=1",(cost,))
        cur=c.execute("INSERT INTO paper_trades(symbol,side,quantity,entry,stop,target) VALUES(?,?,?,?,?,?)",
                      (symbol,"BUY",sizing["quantity"],price,stop,target))
        return {"trade_id":cur.lastrowid,"symbol":symbol,"entry":price,"stop":stop,"target":target,**sizing}

def close_trade(trade_id:int,price:float):
    with _db() as c:
        t=c.execute("SELECT * FROM paper_trades WHERE id=? AND status='OPEN'",(trade_id,)).fetchone()
        if not t: raise ValueError("Open paper trade not found")
        pnl=(price-float(t["entry"]))*float(t["quantity"])
        proceeds=float(t["quantity"])*price
        c.execute("UPDATE paper_account SET cash=cash+?, realized_pnl=realized_pnl+? WHERE id=1",(proceeds,pnl))
        c.execute("UPDATE paper_trades SET status='CLOSED',exit=?,pnl=?,closed_at=CURRENT_TIMESTAMP WHERE id=?",
                  (price,pnl,trade_id))
        return {"trade_id":trade_id,"exit":price,"pnl":round(pnl,8)}
