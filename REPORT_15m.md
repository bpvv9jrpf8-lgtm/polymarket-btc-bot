# BTC 15m paper trading report

Updated: 2026-12-28 11:15 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 30 | 56.7% | 58.1% | -5.69 | -0.190 | +4.00 / -5.67 | 3 |
| control_random | 1631 | 49.5% | 49.4% | -44.57 | -0.027 | +3.38 / -3.37 | 12 |
| fade | 8 | 12.5% | 22.5% | -8.29 | -1.036 | +7.46 / -2.25 | 5 |
| fair_03 | 1792 | 50.2% | 49.3% | +74.80 | +0.042 | +4.20 / -4.14 | 12 |
| fair_10 | 1565 | 49.4% | 45.0% | +613.60 | +0.392 | +4.62 / -3.73 | 13 |
| fair_fav | 1639 | 68.0% | 64.9% | +433.74 | +0.265 | +3.28 / -6.15 | 5 |
| late_favorite | 741 | 86.0% | 87.0% | -92.34 | -0.125 | +1.26 / -8.63 | 3 |
| maker_fav | 841 | 80.5% | 86.3% | -488.80 | -0.581 | +1.35 / -8.57 | 3 |
| momentum | 937 | 66.2% | 62.4% | +310.33 | +0.331 | +3.67 / -6.20 | 4 |
| pct_scalp | 1505 | 38.1% | n/a | -312.18 | -0.207 | +1.55 / -1.29 | 12 |
| scalp | 631 | 44.7% | n/a | -79.78 | -0.126 | +1.05 / -1.08 | 15 |
| ALL | 11320 | 56.5% | n/a | +400.83 | +0.035 | +2.97 / -3.78 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
