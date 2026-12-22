# BTC 5m paper trading report

Updated: 2026-12-22 17:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 43 | 51.2% | 52.2% | -6.53 | -0.152 | +4.41 / -4.93 | 3 |
| control_random | 3603 | 47.7% | 48.8% | -540.11 | -0.150 | +2.92 / -2.94 | 15 |
| fade | 168 | 25.6% | 20.7% | +76.83 | +0.457 | +7.82 / -2.07 | 17 |
| fair_03 | 4164 | 39.9% | 39.1% | +146.35 | +0.035 | +4.79 / -3.12 | 14 |
| fair_10 | 3680 | 38.3% | 35.4% | +920.12 | +0.250 | +5.34 / -2.91 | 15 |
| fair_fav | 2724 | 69.0% | 67.0% | +441.08 | +0.162 | +3.03 / -6.22 | 6 |
| late_favorite | 920 | 88.4% | 87.6% | +48.29 | +0.052 | +1.20 / -8.69 | 3 |
| maker_fav | 805 | 71.6% | 87.3% | -1265.40 | -1.572 | +1.24 / -8.65 | 5 |
| momentum | 789 | 60.6% | 59.7% | +30.75 | +0.039 | +3.87 / -5.85 | 8 |
| pct_scalp | 2250 | 46.0% | n/a | -462.87 | -0.206 | +1.96 / -2.05 | 11 |
| scalp | 327 | 54.4% | n/a | +10.00 | +0.031 | +1.61 / -1.86 | 9 |
| ALL | 19473 | 50.4% | n/a | -601.48 | -0.031 | +3.31 / -3.42 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
