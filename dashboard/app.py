import streamlit as st
from cryptopilot.services import get_status, get_events, startup

st.set_page_config(page_title="CryptoPilot AI", page_icon="🧭", layout="wide")
startup()

st.title("🧭 CryptoPilot AI")
st.caption("Milestone 1 · Binance · Hybrid-ready foundation · Paper mode only")

status = get_status()
a, b, c = st.columns(3)
a.metric("System", status["status"].upper())
b.metric("Trading mode", status["trading_mode"].upper())
c.metric("Live trading", "DISABLED")

st.subheader("System status")
st.json(status)

st.subheader("Recent system events")
events = get_events(20)
if events:
    st.dataframe(events, use_container_width=True, hide_index=True)
else:
    st.info("No events recorded yet.")

st.warning("This milestone is a foundation only. It does not place orders or manage real funds.")
