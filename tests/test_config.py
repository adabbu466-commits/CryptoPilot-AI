import pytest
from cryptopilot.config import Settings

def test_default_safety_settings():
    s = Settings()
    assert s.trading_mode == "paper"
    assert s.live_trading_enabled is False

def test_live_mode_is_rejected():
    s = Settings(trading_mode="live", live_trading_enabled=False)
    with pytest.raises(ValueError):
        s.validate()

def test_live_flag_is_rejected():
    s = Settings(trading_mode="paper", live_trading_enabled=True)
    with pytest.raises(ValueError):
        s.validate()
