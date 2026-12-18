# BTC 5m paper trading report

Updated: 2026-12-18 21:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 33 | 51.5% | 53.0% | -6.64 | -0.201 | +4.36 / -5.05 | 2 |
| control_random | 2835 | 47.8% | 49.0% | -427.15 | -0.151 | +2.87 / -2.91 | 15 |
| fade | 116 | 25.9% | 20.8% | +54.96 | +0.474 | +7.84 / -2.10 | 10 |
| fair_03 | 3355 | 39.2% | 38.7% | +29.08 | +0.009 | +4.83 / -3.10 | 14 |
| fair_10 | 2954 | 37.0% | 34.9% | +509.27 | +0.172 | +5.38 / -2.89 | 15 |
| fair_fav | 2141 | 68.9% | 67.0% | +327.11 | +0.153 | +3.03 / -6.23 | 6 |
| late_favorite | 752 | 88.8% | 87.6% | +72.95 | +0.097 | +1.21 / -8.72 | 3 |
| maker_fav | 633 | 71.2% | 87.2% | -1012.90 | -1.600 | +1.25 / -8.65 | 5 |
| momentum | 665 | 60.8% | 59.7% | +38.68 | +0.058 | +3.88 / -5.85 | 8 |
| pct_scalp | 1769 | 46.4% | n/a | -342.30 | -0.193 | +1.97 / -2.06 | 11 |
| scalp | 273 | 53.8% | n/a | -1.67 | -0.006 | +1.57 / -1.85 | 9 |
| ALL | 15526 | 50.1% | n/a | -758.61 | -0.049 | +3.30 / -3.41 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
