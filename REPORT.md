# BTC 5m paper trading report

Updated: 2026-12-19 02:45 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 34 | 52.9% | 53.3% | -2.99 | -0.088 | +4.32 / -5.05 | 2 |
| control_random | 2874 | 47.7% | 48.9% | -455.32 | -0.158 | +2.87 / -2.92 | 15 |
| fade | 119 | 26.1% | 20.7% | +59.87 | +0.503 | +7.84 / -2.08 | 10 |
| fair_03 | 3402 | 38.9% | 38.7% | -39.74 | -0.012 | +4.83 / -3.10 | 14 |
| fair_10 | 2998 | 36.9% | 34.9% | +487.77 | +0.163 | +5.39 / -2.90 | 15 |
| fair_fav | 2174 | 68.8% | 67.0% | +294.19 | +0.135 | +3.03 / -6.23 | 6 |
| late_favorite | 765 | 88.8% | 87.7% | +67.48 | +0.088 | +1.20 / -8.72 | 3 |
| maker_fav | 646 | 71.1% | 87.2% | -1046.10 | -1.619 | +1.24 / -8.65 | 5 |
| momentum | 674 | 61.0% | 59.7% | +52.24 | +0.078 | +3.87 / -5.85 | 8 |
| pct_scalp | 1798 | 46.4% | n/a | -342.40 | -0.190 | +1.97 / -2.06 | 11 |
| scalp | 278 | 53.6% | n/a | -5.80 | -0.021 | +1.57 / -1.86 | 9 |
| ALL | 15762 | 50.0% | n/a | -930.78 | -0.059 | +3.30 / -3.42 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
