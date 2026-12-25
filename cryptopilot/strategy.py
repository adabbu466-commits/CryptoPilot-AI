from cryptopilot.indicators import analyze_closes

def evaluate_symbol(symbol: str, candles: list[list[float]]) -> dict:
    closes=[float(row[4]) for row in candles if len(row)>4]
    metrics=analyze_closes(closes)
    signal="HOLD"; reasons=[]
    if metrics["ema9"]>metrics["ema21"] and 45<=metrics["rsi14"]<=68:
        signal="BUY"; reasons.append("EMA9 above EMA21 and RSI confirms positive momentum")
    elif metrics["ema9"]<metrics["ema21"] and metrics["rsi14"]<45:
        signal="AVOID"; reasons.append("Bearish EMA alignment with weak RSI")
    else: reasons.append("No high-quality entry condition")
    return {"symbol":symbol,"signal":signal,"confidence":0.65 if signal=="BUY" else 0.35,
            "reasons":reasons,**metrics}
