import pytest
import pandas as pd
import numpy as np
from src.crypto_trading.strategies import generate_signals

def test_generate_signals():
    n = 100
    rng = np.random.default_rng(42)
    close = 100 + np.cumsum(rng.normal(0, 1, n))
    df = pd.DataFrame({
        "open": close,
        "high": close + 1,
        "low": close - 1,
        "close": close,
        "volume": rng.uniform(1000, 5000, n)
    })
    signals = generate_signals(df, "major")
    assert len(signals) >= 1
    assert signals[0]["side"] in ("buy", "sell", "hold")
    assert "score" in signals[0]
