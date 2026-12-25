# BTC 5m paper trading report

Updated: 2026-12-25 08:15 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 45 | 51.1% | 52.3% | -7.53 | -0.167 | +4.45 / -4.99 | 3 |
| control_random | 4087 | 47.8% | 48.9% | -578.56 | -0.142 | +2.91 / -2.93 | 15 |
| fade | 185 | 26.5% | 20.5% | +104.20 | +0.563 | +7.84 / -2.06 | 17 |
| fair_03 | 4678 | 40.4% | 39.3% | +313.70 | +0.067 | +4.76 / -3.11 | 14 |
| fair_10 | 4133 | 38.7% | 35.5% | +1162.10 | +0.281 | +5.31 / -2.89 | 15 |
| fair_fav | 3090 | 69.8% | 67.1% | +697.31 | +0.226 | +3.02 / -6.22 | 6 |
| late_favorite | 1039 | 88.8% | 87.6% | +108.16 | +0.104 | +1.21 / -8.70 | 3 |
| maker_fav | 899 | 71.9% | 87.3% | -1385.80 | -1.541 | +1.24 / -8.65 | 5 |
| momentum | 853 | 61.2% | 59.8% | +79.96 | +0.094 | +3.86 / -5.85 | 8 |
| pct_scalp | 2510 | 46.4% | n/a | -469.85 | -0.187 | +1.96 / -2.04 | 11 |
| scalp | 352 | 54.3% | n/a | +11.67 | +0.033 | +1.61 / -1.84 | 9 |
| ALL | 21871 | 50.8% | n/a | +35.37 | +0.002 | +3.30 / -3.41 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
