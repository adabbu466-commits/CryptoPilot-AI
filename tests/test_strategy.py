from cryptopilot.indicators import ema, rsi, analyze_closes
from cryptopilot.risk import position_size
from cryptopilot.strategy import evaluate_symbol

def test_ema_and_rsi_are_finite():
    values=[100+i for i in range(40)]
    assert ema(values,9)[-1] > ema(values,21)[-1]
    assert 0 <= rsi(values) <= 100
    assert analyze_closes(values)["trend"] == "bullish"

def test_position_size_respects_risk_budget():
    sizing=position_size(1000,100,99,0.5)
    assert round(sizing["risk_cash"],2)==5
    assert round(sizing["quantity"]*(100-99),2)==5

def test_strategy_returns_known_signal_shape():
    candles=[[i,1,1,1,100+i,1] for i in range(40)]
    result=evaluate_symbol("TEST/USDT",candles)
    assert result["symbol"]=="TEST/USDT"
    assert result["signal"] in {"BUY","HOLD","AVOID"}
