# BTC 5m paper trading report

Updated: 2026-12-21 12:15 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 40 | 50.0% | 53.2% | -14.79 | -0.370 | +4.29 / -5.03 | 2 |
| control_random | 3361 | 47.8% | 48.9% | -452.24 | -0.135 | +2.92 / -2.94 | 15 |
| fade | 154 | 26.6% | 20.7% | +85.49 | +0.555 | +7.82 / -2.08 | 12 |
| fair_03 | 3909 | 39.8% | 39.1% | +124.91 | +0.032 | +4.80 / -3.12 | 14 |
| fair_10 | 3456 | 37.7% | 35.3% | +708.83 | +0.205 | +5.35 / -2.91 | 15 |
| fair_fav | 2545 | 68.9% | 67.0% | +360.90 | +0.142 | +3.02 / -6.23 | 6 |
| late_favorite | 861 | 88.4% | 87.6% | +45.32 | +0.053 | +1.20 / -8.72 | 3 |
| maker_fav | 761 | 71.4% | 87.3% | -1210.40 | -1.591 | +1.24 / -8.64 | 5 |
| momentum | 738 | 60.3% | 59.7% | +11.00 | +0.015 | +3.88 / -5.85 | 8 |
| pct_scalp | 2102 | 45.9% | n/a | -446.72 | -0.213 | +1.96 / -2.06 | 11 |
| scalp | 304 | 53.9% | n/a | +1.78 | +0.006 | +1.60 / -1.86 | 9 |
| ALL | 18231 | 50.2% | n/a | -785.90 | -0.043 | +3.31 / -3.43 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
