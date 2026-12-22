# BTC 5m paper trading report

Updated: 2026-12-22 05:30 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 42 | 50.0% | 52.2% | -11.18 | -0.266 | +4.40 / -4.93 | 3 |
| control_random | 3504 | 47.8% | 48.8% | -478.27 | -0.136 | +2.93 / -2.94 | 15 |
| fade | 161 | 26.1% | 20.6% | +82.17 | +0.510 | +7.82 / -2.07 | 17 |
| fair_03 | 4060 | 39.8% | 39.1% | +133.77 | +0.033 | +4.80 / -3.12 | 14 |
| fair_10 | 3590 | 38.1% | 35.3% | +851.90 | +0.237 | +5.35 / -2.91 | 15 |
| fair_fav | 2645 | 68.8% | 66.9% | +371.21 | +0.140 | +3.03 / -6.22 | 6 |
| late_favorite | 898 | 88.3% | 87.7% | +38.72 | +0.043 | +1.20 / -8.70 | 3 |
| maker_fav | 781 | 71.3% | 87.3% | -1247.50 | -1.597 | +1.24 / -8.65 | 5 |
| momentum | 767 | 60.4% | 59.7% | +13.21 | +0.017 | +3.88 / -5.86 | 8 |
| pct_scalp | 2192 | 45.9% | n/a | -463.57 | -0.211 | +1.96 / -2.05 | 11 |
| scalp | 321 | 54.8% | n/a | +8.72 | +0.027 | +1.60 / -1.88 | 9 |
| ALL | 18961 | 50.3% | n/a | -700.79 | -0.037 | +3.32 / -3.43 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
