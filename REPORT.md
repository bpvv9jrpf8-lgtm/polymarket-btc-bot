# BTC 5m paper trading report

Updated: 2026-12-06 10:15 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 10 | 50.0% | 51.1% | -1.59 | -0.159 | +4.21 / -4.53 | 2 |
| control_random | 608 | 48.8% | 49.6% | -65.92 | -0.108 | +2.85 / -2.93 | 11 |
| fade | 34 | 14.7% | 20.6% | -21.35 | -0.628 | +7.87 / -2.09 | 8 |
| fair_03 | 968 | 38.1% | 38.0% | -26.68 | -0.028 | +4.92 / -3.07 | 12 |
| fair_10 | 870 | 33.4% | 33.5% | -41.15 | -0.047 | +5.50 / -2.84 | 15 |
| fair_fav | 523 | 69.4% | 67.1% | +99.46 | +0.190 | +3.04 / -6.28 | 6 |
| late_favorite | 218 | 89.4% | 87.2% | +43.80 | +0.201 | +1.26 / -8.74 | 2 |
| maker_fav | 135 | 72.6% | 87.3% | -198.30 | -1.469 | +1.26 / -8.69 | 4 |
| momentum | 245 | 60.0% | 58.2% | +33.41 | +0.136 | +4.05 / -5.73 | 6 |
| pct_scalp | 410 | 47.3% | n/a | -52.65 | -0.128 | +2.05 / -2.08 | 7 |
| scalp | 86 | 52.3% | n/a | -3.28 | -0.038 | +1.54 / -1.77 | 5 |
| ALL | 4107 | 48.9% | n/a | -234.25 | -0.057 | +3.41 / -3.38 | 16 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
