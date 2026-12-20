# BTC 5m paper trading report

Updated: 2026-12-20 01:45 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 34 | 52.9% | 53.3% | -2.99 | -0.088 | +4.32 / -5.05 | 2 |
| control_random | 3067 | 48.0% | 49.0% | -391.86 | -0.128 | +2.91 / -2.93 | 15 |
| fade | 140 | 28.6% | 20.8% | +104.05 | +0.743 | +7.81 / -2.08 | 10 |
| fair_03 | 3597 | 39.3% | 38.8% | +51.42 | +0.014 | +4.82 / -3.10 | 14 |
| fair_10 | 3177 | 37.3% | 35.0% | +615.76 | +0.194 | +5.38 / -2.89 | 15 |
| fair_fav | 2313 | 69.0% | 67.0% | +343.35 | +0.148 | +3.02 / -6.22 | 6 |
| late_favorite | 796 | 88.7% | 87.7% | +64.50 | +0.081 | +1.20 / -8.73 | 3 |
| maker_fav | 698 | 71.1% | 87.3% | -1132.70 | -1.623 | +1.24 / -8.65 | 5 |
| momentum | 696 | 60.6% | 59.8% | +26.50 | +0.038 | +3.87 / -5.87 | 8 |
| pct_scalp | 1917 | 46.2% | n/a | -391.03 | -0.204 | +1.97 / -2.07 | 11 |
| scalp | 291 | 54.0% | n/a | +4.23 | +0.015 | +1.60 / -1.85 | 9 |
| ALL | 16726 | 50.2% | n/a | -708.78 | -0.042 | +3.31 / -3.42 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
