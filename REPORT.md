# BTC 5m paper trading report

Updated: 2026-12-17 22:05 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 28 | 53.6% | 52.1% | +2.70 | +0.096 | +4.48 / -4.96 | 2 |
| control_random | 2643 | 47.5% | 48.8% | -420.84 | -0.159 | +2.89 / -2.92 | 15 |
| fade | 107 | 25.2% | 20.9% | +42.34 | +0.396 | +7.84 / -2.12 | 10 |
| fair_03 | 3144 | 39.0% | 38.8% | -56.70 | -0.018 | +4.82 / -3.12 | 12 |
| fair_10 | 2764 | 36.9% | 35.0% | +414.42 | +0.150 | +5.39 / -2.92 | 15 |
| fair_fav | 2004 | 68.5% | 67.0% | +212.83 | +0.106 | +3.03 / -6.23 | 6 |
| late_favorite | 704 | 88.5% | 87.7% | +41.18 | +0.058 | +1.20 / -8.71 | 3 |
| maker_fav | 590 | 71.4% | 87.3% | -941.20 | -1.595 | +1.24 / -8.67 | 5 |
| momentum | 622 | 60.1% | 59.5% | +8.04 | +0.013 | +3.89 / -5.83 | 8 |
| pct_scalp | 1660 | 46.4% | n/a | -324.20 | -0.195 | +1.96 / -2.07 | 11 |
| scalp | 256 | 54.3% | n/a | +5.85 | +0.023 | +1.58 / -1.83 | 9 |
| ALL | 14522 | 49.9% | n/a | -1015.57 | -0.070 | +3.30 / -3.43 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
