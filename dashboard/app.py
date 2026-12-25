"""CryptoPilot Streamlit dashboard entry point."""
# Streamlit Cloud can use dashboard/ as its import root; add repository root.
import sys
from pathlib import Path
PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import streamlit as st
import pandas as pd
from cryptopilot.market_data import BinancePublicMarket
from cryptopilot.strategy import evaluate_symbol
from cryptopilot.paper import account, open_trade, close_trade
from cryptopilot.backtest import run_backtest

st.set_page_config(page_title="CryptoPilot AI", page_icon="🧭", layout="wide")
st.title("🧭 CryptoPilot AI")
st.caption("Binance Spot · Market analysis · Paper trading only · Live orders disabled")
market = BinancePublicMarket()
with st.sidebar:
    st.header("Controls")
    symbol = st.text_input("Trading pair", "BTC/USDT").upper().strip()
    timeframe = st.selectbox("Timeframe", ["5m", "15m", "1h", "4h", "1d"], index=2)
    st.info("Paper account starts with 1,000 virtual USDT. No real funds or API keys are used.")
tabs = st.tabs(["Market scanner", "Paper portfolio", "Backtesting", "System safety"])
with tabs[0]:
    st.subheader("Top Binance USDT markets")
    if st.button("Scan top markets", type="primary"):
        try: st.session_state["scan_rows"] = market.top_usdt(20)
        except Exception as e: st.error(f"Binance connection error: {e}")
    if "scan_rows" in st.session_state: st.dataframe(pd.DataFrame(st.session_state["scan_rows"]), use_container_width=True)
    if st.button("Analyze selected pair"):
        try: st.session_state["analysis"] = evaluate_symbol(symbol, market.candles(symbol, timeframe, 150))
        except Exception as e: st.error(f"Analysis failed: {e}")
    if "analysis" in st.session_state:
        a = st.session_state["analysis"]
        c1,c2,c3 = st.columns(3); c1.metric("Signal",a["signal"]); c2.metric("RSI 14",round(a["rsi14"],2)); c3.metric("Last price",a["price"])
        st.json(a)
        if a["signal"] == "BUY" and st.button("Open paper position"):
            try: st.success(open_trade(a["symbol"],a["price"]))
            except Exception as e: st.error(str(e))
with tabs[1]:
    st.subheader("Virtual portfolio")
    try:
        a=account(); c1,c2=st.columns(2); c1.metric("Available cash",f'{a["cash"]:.2f} USDT'); c2.metric("Realized P&L",f'{a["realized_pnl"]:.2f} USDT')
        trades=a["trades"]
        if trades: st.dataframe(pd.DataFrame(trades),use_container_width=True)
        open_trades=[t for t in trades if t["status"]=="OPEN"]
        if open_trades:
            ids={f'#{t["id"]} {t["symbol"]} @ {t["entry"]}':t["id"] for t in open_trades}
            choice=st.selectbox("Close paper trade",list(ids))
            if st.button("Close at current market price"):
                t=next(x for x in open_trades if x["id"]==ids[choice]); px=market.ticker(t["symbol"])["last"]
                st.success(close_trade(t["id"],float(px))); st.rerun()
    except Exception as e: st.error(str(e))
with tabs[2]:
    st.subheader("Historical simulation")
    bt_symbol=st.text_input("Backtest pair","BTC/USDT",key="bt_symbol")
    bt_tf=st.selectbox("Backtest timeframe",["1h","4h","1d"],key="bt_tf")
    if st.button("Run backtest"):
        try: st.json(run_backtest(bt_symbol,market.candles(bt_symbol,bt_tf,500)))
        except Exception as e: st.error(str(e))
with tabs[3]:
    st.success("Live trading: DISABLED")
    st.write("Public Binance market data and a virtual paper portfolio only.")
    st.write("No exchange credentials, private account access, withdrawals, or live order endpoints are implemented.")
    st.warning("Signals are educational rule-based analysis, not guarantees or financial advice.")
