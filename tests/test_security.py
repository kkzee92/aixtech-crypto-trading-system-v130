import pytest
from src.crypto_trading.security import redact_secrets, RateLimiter, CircuitBreaker, validate_input
import pandas as pd

def test_redact():
    text = "sk-abc123def456ghi789jkl012 and 0x1234567890abcdef1234567890abcdef12345678"
    redacted = redact_secrets(text)
    assert "REDACTED" in redacted
    assert "sk-" not in redacted

def test_rate_limiter():
    rl = RateLimiter(capacity=2, refill_rate=10)
    assert rl.allow()
    assert rl.allow()
    assert not rl.allow()

def test_circuit_breaker():
    cb = CircuitBreaker(failure_threshold=2, recovery_timeout=0.1)
    assert cb.allow()
    cb.record_failure()
    cb.record_failure()
    assert not cb.allow()

def test_validate():
    df = pd.DataFrame({"close": [1], "high": [1], "low": [1], "volume": [1]})
    assert not validate_input(df)  # too short
    df = pd.DataFrame({"close": range(20), "high": range(20), "low": range(20), "volume": range(20)})
    assert validate_input(df)
