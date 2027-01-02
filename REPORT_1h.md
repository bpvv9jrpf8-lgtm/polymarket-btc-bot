# BTC 1h paper trading report

Updated: 2027-01-02 07:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 12 | 83.3% | 57.4% | +30.50 | +2.542 | +4.07 / -5.10 | 1 |
| control_random | 525 | 51.0% | 50.4% | +14.04 | +0.027 | +3.23 / -3.32 | 9 |
| fair_03 | 564 | 45.9% | 45.9% | -26.78 | -0.047 | +4.63 / -4.02 | 15 |
| fair_10 | 490 | 45.5% | 44.5% | +30.26 | +0.062 | +4.33 / -3.50 | 12 |
| fair_fav | 527 | 63.4% | 63.1% | -9.08 | -0.017 | +3.46 / -6.04 | 8 |
| late_favorite | 284 | 88.0% | 86.0% | +49.30 | +0.174 | +1.34 / -8.38 | 2 |
| maker_fav | 371 | 83.8% | 85.0% | -42.90 | -0.116 | +1.49 / -8.43 | 3 |
| momentum | 354 | 60.2% | 61.9% | -77.24 | -0.218 | +3.71 / -6.15 | 7 |
| pct_scalp | 501 | 29.1% | n/a | -151.65 | -0.303 | +1.35 / -0.98 | 25 |
| scalp | 443 | 34.3% | n/a | -103.66 | -0.234 | +0.73 / -0.74 | 12 |
| ALL | 4071 | 53.2% | n/a | -287.21 | -0.071 | +2.83 / -3.36 | 10 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
