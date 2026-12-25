from math import isfinite

def ema(values: list[float], period: int) -> list[float]:
    if not values: return []
    alpha=2/(period+1); out=[float(values[0])]
    for value in values[1:]: out.append(float(value)*alpha+out[-1]*(1-alpha))
    return out

def rsi(values: list[float], period: int=14) -> float:
    if len(values)<period+1: return 50.0
    gains=[]; losses=[]
    for a,b in zip(values[-period-1:-1],values[-period:]):
        change=b-a; gains.append(max(change,0)); losses.append(max(-change,0))
    avg_gain=sum(gains)/period; avg_loss=sum(losses)/period
    if avg_loss==0: return 100.0 if avg_gain else 50.0
    return 100-(100/(1+avg_gain/avg_loss))

def analyze_closes(closes: list[float]) -> dict:
    if len(closes)<30: raise ValueError("At least 30 candles are required")
    fast=ema(closes,9); slow=ema(closes,21); strength=rsi(closes)
    price=float(closes[-1])
    return {"price":price,"ema9":fast[-1],"ema21":slow[-1],"rsi14":strength,
            "trend":"bullish" if fast[-1]>slow[-1] else "bearish",
            "valid":all(isfinite(float(x)) for x in closes)}
