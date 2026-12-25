from cryptopilot.binance_public import fetch_exchange_status

if __name__ == "__main__":
    try:
        print(fetch_exchange_status())
    except Exception as exc:
        raise SystemExit(f"Public Binance check failed: {exc}")
