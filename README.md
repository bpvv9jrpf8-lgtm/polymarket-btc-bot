# Polymarket US — BTC 5-minute paper trading bot

Collects Polymarket US BTC 5-minute Up/Down prices and paper-trades 4 strategies
(momentum, late_favorite, fade, candles, scalp, fair_03, fair_10). **No real orders, no API keys.**

- Results: see [REPORT.md](REPORT.md) (updates after every run)
- Raw data: `data/`
- Runs automatically every 6 hours via GitHub Actions. Manual 20-minute test run:
  Actions → btc5m-paper-bot → Run workflow.

## Live trading (real money) — OFF by default

Only `fair_03` trades for real: 1 contract per trade, limit + immediate-or-cancel
orders (never fills at a worse price), stops for the day after -$10.

Turn on (phone browser, repo page):
1. Settings → Secrets and variables → Actions → **Secrets** → New repository secret:
   `POLYMARKET_KEY_ID` and `POLYMARKET_SECRET_KEY` (from polymarket.us/developer).
2. Same page → **Variables** tab → New repository variable: `LIVE_TRADING` = `on`.

Turn off: change `LIVE_TRADING` to `off` (applies from the next run). To stop
immediately: Actions → the running btc5m-paper-bot run → Cancel workflow.
Live results appear in REPORT.md under "LIVE".
