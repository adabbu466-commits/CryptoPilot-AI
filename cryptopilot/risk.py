def position_size(equity:float,entry:float,stop:float,risk_pct:float=1.0)->dict:
    if equity<=0 or entry<=0 or stop<=0 or entry<=stop: raise ValueError("Invalid equity/entry/stop values")
    risk_cash=equity*min(max(risk_pct,0.1),1.0)/100
    qty=risk_cash/(entry-stop)
    return {"risk_cash":round(risk_cash,8),"quantity":round(qty,8),
            "notional":round(qty*entry,8),"risk_percent":min(max(risk_pct,0.1),1.0)}
