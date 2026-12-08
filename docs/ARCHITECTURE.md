# Cyber and Data Security Architecture (v130 Zero-Trust)

## Threat Model
- API key or credential leakage
- Data exfiltration of signals, positions, or strategies
- Market data manipulation or anomalous regimes
- Strategy reverse engineering
- Supply-chain / dependency risks
- Insider or process-level privilege escalation

## Security Layers

### 1. Identity & Access
- No hard-coded secrets. Environment or encrypted vault only.
- Scoped, short-lived credentials (read-only for research).
- Principle of least privilege per module.
- Explicit key rotation guidance in audit and docs.

### 2. Data Protection
- Further expanded redaction of secrets in all logs and outputs (including additional wallet formats, 0x/ETH/BTC/SOL/TRON, base58 variants, JWTs, cloud/exchange keys, long hex/base58, mnemonics/passphrases, Slack/Discord/Telegram tokens, Google OAuth).
- HMAC-signed audit entries.
- Merkle tree integrity for the audit log.
- Improved differential privacy noise stubs for sensitive research scores/outputs with configurable sensitivity.
- Optional encryption stubs for sensitive research data.
- No plaintext sensitive data persisted beyond necessity.
- Basic input validation helpers.

### 3. Runtime Protection
- Adaptive token-bucket rate limiting with burst capacity, asset-class awareness, and tighter limits for high-volatility classes.
- Multi-stat anomaly detection (volatility, residual, autocorrelation, entropy, spectral proxies, channel position, Supertrend/Ichimoku/Heikin-Ashi alignment).
- Refined circuit-breaker pattern with exponential recovery on extreme scores or data quality failures.
- Strict input validation on synthetic and external feeds.

### 4. Monitoring & Response
- Immutable append-only audit log with hash chaining.
- Merkle root for integrity verification.
- Alerting stubs on rate-limit hits, anomaly vetoes, or circuit-breaker trips.

### 5. Secure Development
- Paper-only by default.
- CI includes basic secret scanning and unit tests.
- Dependency pinning recommended.

## Asset Class Considerations
- **Major / Large-alt**: Balanced multi-factor (RSI + BB + MACD + Stochastic + Supertrend + Keltner + Momentum + OBV + Ichimoku + VWAP + Heikin-Ashi) with multi-horizon, multi-TF, and entropy-weighted confirmation.
- **Mid / Small / High-vol**: Higher oscillator and channel weight, wider adaptive thresholds, volume proxy + confirmation emphasis.
- **Stable**: Tighter thresholds, mean-reversion bias, lower volatility sensitivity.
- **Perp**: Funding-aware proxies (stubs), moderate leverage awareness in sizing (paper only).
- **DeFi**: Liquidity, OBV, volume profile, and on-chain proxy weighting.

All strategies remain paper-only. No live execution path is implemented.
