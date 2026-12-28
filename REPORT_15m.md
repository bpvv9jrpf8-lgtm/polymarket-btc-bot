# BTC 15m paper trading report

Updated: 2026-12-28 05:30 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 30 | 56.7% | 58.1% | -5.69 | -0.190 | +4.00 / -5.67 | 3 |
| control_random | 1611 | 49.5% | 49.3% | -31.81 | -0.020 | +3.39 / -3.36 | 12 |
| fade | 8 | 12.5% | 22.5% | -8.29 | -1.036 | +7.46 / -2.25 | 5 |
| fair_03 | 1770 | 49.9% | 49.3% | +27.85 | +0.016 | +4.19 / -4.15 | 12 |
| fair_10 | 1546 | 49.2% | 45.0% | +577.04 | +0.373 | +4.62 / -3.73 | 13 |
| fair_fav | 1618 | 67.9% | 64.9% | +402.19 | +0.249 | +3.28 / -6.15 | 5 |
| late_favorite | 729 | 85.7% | 87.0% | -108.35 | -0.149 | +1.26 / -8.63 | 3 |
| maker_fav | 830 | 80.4% | 86.3% | -495.90 | -0.597 | +1.35 / -8.57 | 3 |
| momentum | 928 | 66.2% | 62.4% | +307.36 | +0.331 | +3.67 / -6.20 | 4 |
| pct_scalp | 1486 | 38.0% | n/a | -313.54 | -0.211 | +1.55 / -1.29 | 12 |
| scalp | 625 | 44.6% | n/a | -81.36 | -0.130 | +1.04 / -1.08 | 15 |
| ALL | 11181 | 56.4% | n/a | +269.50 | +0.024 | +2.97 / -3.78 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
