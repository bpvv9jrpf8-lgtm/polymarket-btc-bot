# BTC 15m paper trading report

Updated: 2027-01-02 18:46 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 37 | 59.5% | 57.5% | +5.25 | +0.142 | +4.10 / -5.67 | 4 |
| control_random | 2057 | 49.8% | 49.9% | -89.72 | -0.044 | +3.31 / -3.36 | 12 |
| fade | 13 | 23.1% | 23.3% | -0.78 | -0.060 | +7.46 / -2.32 | 5 |
| fair_03 | 2262 | 50.7% | 49.2% | +242.81 | +0.107 | +4.21 / -4.11 | 12 |
| fair_10 | 1966 | 50.0% | 44.8% | +943.65 | +0.480 | +4.64 / -3.68 | 13 |
| fair_fav | 2070 | 68.3% | 64.7% | +647.65 | +0.313 | +3.31 / -6.13 | 5 |
| late_favorite | 934 | 86.5% | 87.0% | -68.19 | -0.073 | +1.26 / -8.65 | 3 |
| maker_fav | 1067 | 81.3% | 86.3% | -529.70 | -0.496 | +1.36 / -8.58 | 3 |
| momentum | 1139 | 66.2% | 62.3% | +391.61 | +0.344 | +3.69 / -6.20 | 4 |
| pct_scalp | 1897 | 38.2% | n/a | -399.40 | -0.211 | +1.55 / -1.30 | 14 |
| scalp | 774 | 44.7% | n/a | -88.58 | -0.114 | +1.07 / -1.08 | 15 |
| ALL | 14216 | 56.9% | n/a | +1054.60 | +0.074 | +2.97 / -3.75 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
