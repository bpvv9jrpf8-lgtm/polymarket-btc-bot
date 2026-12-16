# BTC 5m paper trading report

Updated: 2026-12-16 05:50 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 24 | 54.2% | 51.8% | +4.51 | +0.188 | +4.47 / -4.88 | 2 |
| control_random | 2322 | 47.2% | 48.9% | -467.70 | -0.201 | +2.85 / -2.93 | 15 |
| fade | 92 | 27.2% | 21.2% | +51.52 | +0.560 | +7.78 / -2.14 | 10 |
| fair_03 | 2805 | 38.6% | 38.7% | -147.66 | -0.053 | +4.81 / -3.11 | 12 |
| fair_10 | 2465 | 36.8% | 35.1% | +317.26 | +0.129 | +5.36 / -2.91 | 15 |
| fair_fav | 1765 | 68.6% | 67.0% | +207.13 | +0.117 | +3.03 / -6.24 | 6 |
| late_favorite | 609 | 89.5% | 87.6% | +99.53 | +0.163 | +1.21 / -8.73 | 3 |
| maker_fav | 513 | 71.9% | 87.4% | -791.10 | -1.542 | +1.24 / -8.67 | 5 |
| momentum | 547 | 60.9% | 59.3% | +58.36 | +0.107 | +3.90 / -5.79 | 8 |
| pct_scalp | 1461 | 46.5% | n/a | -281.12 | -0.192 | +1.96 / -2.06 | 11 |
| scalp | 230 | 55.2% | n/a | +13.78 | +0.060 | +1.58 / -1.81 | 9 |
| ALL | 12833 | 49.8% | n/a | -935.50 | -0.073 | +3.30 / -3.41 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
