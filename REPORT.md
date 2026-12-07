# BTC 5m paper trading report

Updated: 2026-12-07 08:55 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 10 | 50.0% | 51.1% | -1.59 | -0.159 | +4.21 / -4.53 | 2 |
| control_random | 780 | 48.8% | 49.5% | -71.45 | -0.092 | +2.83 / -2.89 | 12 |
| fade | 37 | 18.9% | 21.0% | -8.96 | -0.242 | +7.75 / -2.11 | 8 |
| fair_03 | 1172 | 38.1% | 37.9% | -17.14 | -0.015 | +4.90 / -3.04 | 12 |
| fair_10 | 1043 | 34.0% | 33.5% | +15.35 | +0.015 | +5.51 / -2.82 | 15 |
| fair_fav | 658 | 69.6% | 66.9% | +150.09 | +0.228 | +3.06 / -6.25 | 6 |
| late_favorite | 253 | 90.9% | 87.3% | +85.44 | +0.338 | +1.25 / -8.74 | 2 |
| maker_fav | 173 | 69.4% | 87.3% | -310.50 | -1.795 | +1.24 / -8.67 | 4 |
| momentum | 298 | 60.7% | 58.4% | +55.73 | +0.187 | +4.03 / -5.75 | 6 |
| pct_scalp | 539 | 47.5% | n/a | -74.20 | -0.138 | +1.99 / -2.07 | 7 |
| scalp | 111 | 47.7% | n/a | -24.69 | -0.222 | +1.56 / -1.85 | 9 |
| ALL | 5074 | 49.1% | n/a | -201.92 | -0.040 | +3.39 / -3.35 | 16 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
