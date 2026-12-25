# BTC 5m paper trading report

Updated: 2026-12-25 14:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 45 | 51.1% | 52.3% | -7.53 | -0.167 | +4.45 / -4.99 | 3 |
| control_random | 4130 | 47.8% | 48.9% | -601.53 | -0.146 | +2.90 / -2.93 | 15 |
| fade | 186 | 26.3% | 20.5% | +101.56 | +0.546 | +7.84 / -2.06 | 17 |
| fair_03 | 4730 | 40.3% | 39.3% | +315.69 | +0.067 | +4.76 / -3.10 | 14 |
| fair_10 | 4181 | 38.7% | 35.5% | +1181.87 | +0.283 | +5.31 / -2.89 | 15 |
| fair_fav | 3122 | 69.7% | 67.0% | +703.73 | +0.225 | +3.02 / -6.22 | 6 |
| late_favorite | 1055 | 89.0% | 87.6% | +127.41 | +0.121 | +1.21 / -8.70 | 3 |
| maker_fav | 909 | 71.9% | 87.3% | -1394.20 | -1.534 | +1.24 / -8.65 | 5 |
| momentum | 861 | 61.3% | 59.8% | +92.97 | +0.108 | +3.86 / -5.84 | 8 |
| pct_scalp | 2534 | 46.6% | n/a | -451.14 | -0.178 | +1.96 / -2.04 | 11 |
| scalp | 353 | 54.4% | n/a | +15.29 | +0.043 | +1.62 / -1.84 | 9 |
| ALL | 22106 | 50.8% | n/a | +84.10 | +0.004 | +3.30 / -3.40 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
