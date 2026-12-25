from cryptopilot.strategy import evaluate_symbol

def run_backtest(symbol:str,candles:list[list[float]],fee_rate:float=0.001)->dict:
    closes=[float(x[4]) for x in candles]
    cash=1000.0; qty=0.0; entry=0.0; trades=0; wins=0
    for i in range(30,len(candles)):
        signal=evaluate_symbol(symbol,candles[:i+1])["signal"]
        price=closes[i]
        if signal=="BUY" and qty==0:
            qty=(cash*0.95)/price; entry=price; cash-=qty*price*(1+fee_rate)
        elif signal=="AVOID" and qty>0:
            cash+=qty*price*(1-fee_rate); pnl=(price-entry)*qty
            wins+=pnl>0; trades+=1; qty=0
    equity=cash+qty*closes[-1] if closes else cash
    return {"symbol":symbol,"starting_balance":1000.0,"ending_equity":round(equity,2),
            "return_pct":round((equity/1000-1)*100,2),"closed_trades":trades,
            "win_rate_pct":round((wins/trades)*100,2) if trades else 0,
            "note":"Simplified historical simulation; fees modeled, slippage and live execution are not."}
