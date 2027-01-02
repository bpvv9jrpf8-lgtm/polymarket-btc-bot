# BTC 5m paper trading report

Updated: 2027-01-02 13:05 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 57 | 52.6% | 52.8% | -3.54 | -0.062 | +4.49 / -5.12 | 3 |
| control_random | 5628 | 47.7% | 48.9% | -892.56 | -0.159 | +2.92 / -2.96 | 15 |
| fade | 282 | 24.1% | 20.6% | +88.49 | +0.314 | +7.86 / -2.08 | 17 |
| fair_03 | 6305 | 40.2% | 39.5% | +215.23 | +0.034 | +4.74 / -3.13 | 14 |
| fair_10 | 5605 | 38.5% | 35.8% | +1305.18 | +0.233 | +5.26 / -2.92 | 15 |
| fair_fav | 4212 | 69.4% | 66.8% | +923.74 | +0.219 | +3.05 / -6.22 | 6 |
| late_favorite | 1374 | 88.5% | 87.6% | +94.91 | +0.069 | +1.21 / -8.72 | 3 |
| maker_fav | 1211 | 71.7% | 87.3% | -1888.30 | -1.559 | +1.24 / -8.65 | 5 |
| momentum | 1030 | 62.0% | 59.4% | +222.66 | +0.216 | +3.90 / -5.80 | 8 |
| pct_scalp | 3410 | 46.4% | n/a | -596.48 | -0.175 | +1.96 / -2.02 | 11 |
| scalp | 452 | 56.6% | n/a | +53.49 | +0.118 | +1.58 / -1.79 | 9 |
| ALL | 29566 | 50.6% | n/a | -477.16 | -0.016 | +3.30 / -3.41 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
