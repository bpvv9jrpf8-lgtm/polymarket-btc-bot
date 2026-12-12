# BTC 5m paper trading report

Updated: 2026-12-12 02:25 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 16 | 62.5% | 51.9% | +16.10 | +1.006 | +4.47 / -4.77 | 2 |
| control_random | 1645 | 47.0% | 48.4% | -287.60 | -0.175 | +2.85 / -2.86 | 12 |
| fade | 53 | 17.0% | 21.2% | -24.23 | -0.457 | +7.73 / -2.13 | 8 |
| fair_03 | 2081 | 38.2% | 38.0% | -35.66 | -0.017 | +4.90 / -3.06 | 12 |
| fair_10 | 1827 | 36.8% | 34.3% | +384.38 | +0.210 | +5.45 / -2.84 | 15 |
| fair_fav | 1270 | 69.4% | 67.1% | +238.37 | +0.188 | +3.03 / -6.26 | 6 |
| late_favorite | 452 | 91.4% | 87.5% | +165.62 | +0.366 | +1.23 / -8.74 | 3 |
| maker_fav | 361 | 72.0% | 87.3% | -553.00 | -1.532 | +1.23 / -8.64 | 4 |
| momentum | 467 | 61.5% | 59.1% | +88.21 | +0.189 | +3.92 / -5.76 | 6 |
| pct_scalp | 1055 | 46.9% | n/a | -191.45 | -0.181 | +1.97 / -2.08 | 11 |
| scalp | 188 | 53.7% | n/a | +12.01 | +0.064 | +1.61 / -1.73 | 9 |
| ALL | 9415 | 49.9% | n/a | -187.24 | -0.020 | +3.33 / -3.35 | 16 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
