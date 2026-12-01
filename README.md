# Polymarket US — BTC 5-minute paper trading bot

Collects Polymarket US BTC 5-minute Up/Down prices and paper-trades 4 strategies
(momentum, late_favorite, fade, candles, scalp, fair_03, fair_10). **No real orders, no API keys.**

- Results: see [REPORT.md](REPORT.md) (updates after every run)
- Raw data: `data/`
- Runs automatically every 6 hours via GitHub Actions. Manual 20-minute test run:
  Actions → btc5m-paper-bot → Run workflow.
