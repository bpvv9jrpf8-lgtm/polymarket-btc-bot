# BTC 1h paper trading report

Updated: 2027-01-02 01:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 11 | 81.8% | 57.2% | +26.55 | +2.414 | +4.08 / -5.10 | 1 |
| control_random | 521 | 50.9% | 50.4% | +6.42 | +0.012 | +3.23 / -3.32 | 9 |
| fair_03 | 559 | 46.0% | 45.9% | -19.95 | -0.036 | +4.64 / -4.02 | 15 |
| fair_10 | 486 | 45.3% | 44.5% | +18.66 | +0.038 | +4.31 / -3.50 | 12 |
| fair_fav | 522 | 63.2% | 63.1% | -16.15 | -0.031 | +3.47 / -6.04 | 8 |
| late_favorite | 280 | 87.9% | 86.0% | +44.20 | +0.158 | +1.34 / -8.38 | 2 |
| maker_fav | 368 | 83.7% | 85.0% | -47.70 | -0.130 | +1.49 / -8.43 | 3 |
| momentum | 350 | 59.7% | 61.9% | -92.64 | -0.265 | +3.71 / -6.15 | 7 |
| pct_scalp | 497 | 29.2% | n/a | -149.77 | -0.301 | +1.35 / -0.98 | 25 |
| scalp | 440 | 34.1% | n/a | -104.26 | -0.237 | +0.73 / -0.74 | 12 |
| ALL | 4034 | 53.0% | n/a | -334.64 | -0.083 | +2.83 / -3.37 | 10 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
