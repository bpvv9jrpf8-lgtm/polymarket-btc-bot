# BTC 5m paper trading report

Updated: 2026-12-23 21:45 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 45 | 51.1% | 52.3% | -7.53 | -0.167 | +4.45 / -4.99 | 3 |
| control_random | 3827 | 47.9% | 48.8% | -472.58 | -0.123 | +2.92 / -2.92 | 15 |
| fade | 173 | 26.0% | 20.7% | +86.05 | +0.497 | +7.81 / -2.07 | 17 |
| fair_03 | 4400 | 40.2% | 39.2% | +246.62 | +0.056 | +4.78 / -3.11 | 14 |
| fair_10 | 3898 | 38.3% | 35.4% | +995.63 | +0.255 | +5.33 / -2.90 | 15 |
| fair_fav | 2897 | 69.6% | 67.0% | +629.12 | +0.217 | +3.03 / -6.22 | 6 |
| late_favorite | 973 | 88.7% | 87.5% | +90.68 | +0.093 | +1.21 / -8.68 | 3 |
| maker_fav | 847 | 72.3% | 87.3% | -1272.20 | -1.502 | +1.24 / -8.65 | 5 |
| momentum | 822 | 60.6% | 59.7% | +33.72 | +0.041 | +3.88 / -5.86 | 8 |
| pct_scalp | 2374 | 46.2% | n/a | -464.70 | -0.196 | +1.96 / -2.04 | 11 |
| scalp | 341 | 54.5% | n/a | +14.89 | +0.044 | +1.62 / -1.84 | 9 |
| ALL | 20597 | 50.7% | n/a | -120.29 | -0.006 | +3.31 / -3.41 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
