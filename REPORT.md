# BTC 5m paper trading report

Updated: 2026-12-14 11:35 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 23 | 56.5% | 51.7% | +9.96 | +0.433 | +4.47 / -4.82 | 2 |
| control_random | 2141 | 46.7% | 48.6% | -479.64 | -0.224 | +2.85 / -2.91 | 15 |
| fade | 83 | 25.3% | 21.4% | +29.72 | +0.358 | +7.75 / -2.14 | 10 |
| fair_03 | 2604 | 38.6% | 38.8% | -137.04 | -0.053 | +4.82 / -3.12 | 12 |
| fair_10 | 2291 | 37.0% | 35.1% | +349.53 | +0.153 | +5.37 / -2.91 | 15 |
| fair_fav | 1639 | 68.7% | 67.0% | +209.08 | +0.128 | +3.03 / -6.24 | 6 |
| late_favorite | 566 | 89.9% | 87.6% | +117.88 | +0.208 | +1.21 / -8.75 | 3 |
| maker_fav | 474 | 72.4% | 87.2% | -705.30 | -1.488 | +1.24 / -8.64 | 5 |
| momentum | 513 | 61.8% | 59.2% | +109.29 | +0.213 | +3.91 / -5.76 | 6 |
| pct_scalp | 1360 | 46.6% | n/a | -248.44 | -0.183 | +1.96 / -2.05 | 11 |
| scalp | 215 | 55.3% | n/a | +20.38 | +0.095 | +1.58 / -1.75 | 9 |
| ALL | 11909 | 49.8% | n/a | -724.58 | -0.061 | +3.30 / -3.40 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
