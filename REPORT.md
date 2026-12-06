# BTC 5m paper trading report

Updated: 2026-12-06 04:35 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 10 | 50.0% | 51.1% | -1.59 | -0.159 | +4.21 / -4.53 | 2 |
| control_random | 564 | 48.6% | 49.4% | -66.03 | -0.117 | +2.85 / -2.92 | 11 |
| fade | 32 | 15.6% | 20.7% | -17.38 | -0.543 | +7.87 / -2.10 | 8 |
| fair_03 | 913 | 38.6% | 37.9% | +21.30 | +0.023 | +4.92 / -3.05 | 12 |
| fair_10 | 822 | 33.7% | 33.4% | -11.22 | -0.014 | +5.49 / -2.81 | 15 |
| fair_fav | 484 | 69.2% | 66.9% | +91.35 | +0.189 | +3.05 / -6.26 | 6 |
| late_favorite | 202 | 88.6% | 87.2% | +23.27 | +0.115 | +1.25 / -8.74 | 2 |
| maker_fav | 126 | 72.2% | 87.3% | -189.60 | -1.505 | +1.25 / -8.68 | 4 |
| momentum | 229 | 60.7% | 58.1% | +49.09 | +0.214 | +4.05 / -5.71 | 6 |
| pct_scalp | 377 | 47.7% | n/a | -48.50 | -0.129 | +2.03 / -2.10 | 7 |
| scalp | 80 | 52.5% | n/a | -0.93 | -0.012 | +1.56 / -1.74 | 5 |
| ALL | 3839 | 48.9% | n/a | -150.25 | -0.039 | +3.43 / -3.37 | 16 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
