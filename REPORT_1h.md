# BTC 1h paper trading report

Updated: 2027-01-02 13:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 13 | 76.9% | 57.8% | +24.15 | +1.858 | +4.07 / -5.52 | 1 |
| control_random | 530 | 51.3% | 50.4% | +32.26 | +0.061 | +3.25 / -3.30 | 9 |
| fair_03 | 569 | 45.9% | 45.9% | -24.70 | -0.043 | +4.64 / -4.01 | 15 |
| fair_10 | 494 | 45.1% | 44.5% | +11.29 | +0.023 | +4.33 / -3.52 | 12 |
| fair_fav | 532 | 63.2% | 63.1% | -23.29 | -0.044 | +3.45 / -6.04 | 8 |
| late_favorite | 287 | 87.8% | 86.0% | +43.82 | +0.153 | +1.34 / -8.41 | 2 |
| maker_fav | 374 | 83.7% | 85.0% | -48.00 | -0.128 | +1.49 / -8.42 | 3 |
| momentum | 357 | 59.7% | 61.9% | -96.78 | -0.271 | +3.71 / -6.16 | 7 |
| pct_scalp | 506 | 29.4% | n/a | -149.29 | -0.295 | +1.35 / -0.98 | 25 |
| scalp | 447 | 34.0% | n/a | -106.54 | -0.238 | +0.73 / -0.74 | 12 |
| ALL | 4109 | 53.1% | n/a | -337.07 | -0.082 | +2.83 / -3.37 | 10 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
