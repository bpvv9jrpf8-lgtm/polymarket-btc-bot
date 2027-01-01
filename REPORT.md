# BTC 5m paper trading report

Updated: 2027-01-01 19:40 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 57 | 52.6% | 52.8% | -3.54 | -0.062 | +4.49 / -5.12 | 3 |
| control_random | 5488 | 47.7% | 48.9% | -858.66 | -0.156 | +2.92 / -2.96 | 15 |
| fade | 267 | 24.0% | 20.6% | +81.22 | +0.304 | +7.85 / -2.07 | 17 |
| fair_03 | 6162 | 40.2% | 39.6% | +168.05 | +0.027 | +4.73 / -3.14 | 14 |
| fair_10 | 5471 | 38.5% | 35.9% | +1225.82 | +0.224 | +5.25 / -2.93 | 15 |
| fair_fav | 4125 | 69.4% | 66.9% | +863.00 | +0.209 | +3.05 / -6.23 | 6 |
| late_favorite | 1348 | 88.4% | 87.6% | +87.03 | +0.065 | +1.21 / -8.71 | 3 |
| maker_fav | 1184 | 72.1% | 87.3% | -1790.80 | -1.512 | +1.24 / -8.64 | 5 |
| momentum | 1016 | 61.9% | 59.4% | +204.05 | +0.201 | +3.89 / -5.80 | 8 |
| pct_scalp | 3331 | 46.4% | n/a | -589.74 | -0.177 | +1.96 / -2.02 | 11 |
| scalp | 442 | 56.8% | n/a | +53.91 | +0.122 | +1.58 / -1.79 | 9 |
| ALL | 28891 | 50.6% | n/a | -559.67 | -0.019 | +3.29 / -3.42 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
