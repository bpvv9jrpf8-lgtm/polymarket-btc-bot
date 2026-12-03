#!/usr/bin/env python3
"""
BTC 5-minute Up/Down -- data collector + multi-strategy PAPER trader
for Polymarket US.

This script NEVER places real orders. It reads public market data, records
it, and runs several strategies side by side with fake money so the data
can show which (if any) has a real edge before any real cash is risked.

Commands:
    python btc5m_bot.py inspect              # which BTC markets it finds
    python btc5m_bot.py run [--minutes N]    # collect + paper trade
    python btc5m_bot.py report               # results per strategy -> REPORT.md
"""

import csv
import random
import json
import os
import re
import sys
import time
import urllib.request
from datetime import datetime, timezone

# ------------------------------------------------------------------ settings
SEARCH_QUERIES = ["bitcoin up or down", "btc up or down", "bitcoin hourly"]
SLUG_MUST_CONTAIN = ["btc"]
SLUG_ANY_OF = ["updown", "up-or-down"]

POLL_SEC = 5
# Which BTC Up/Down market family this process trades: 5m, 15m or 1h.
HORIZON = os.environ.get("HORIZON", "5m")
WINDOW_SEC = {"5m": 300, "15m": 900, "1h": 3600}[HORIZON]
SCALE = WINDOW_SEC / 300          # strategy timings were designed for 5 minutes
# slug spellings to try for this horizon (first one that exists wins)
SLUG_TAGS = {"5m": ["5m"], "15m": ["15m"], "1h": ["1h", "60m", "hourly"]}[HORIZON]
CONTRACTS = 10                 # paper size per trade
FEE_COEF = 0.0695              # taker fee = coef * n * p * (1 - p)
TAKER_REBATE = 0.70            # API promo through Dec 31, 2026

DATA_DIR = "data" if HORIZON == "5m" else os.path.join("data", HORIZON)
TRADES_FILE = os.path.join(DATA_DIR, "paper_trades.csv")
REPORT_FILE = "REPORT.md" if HORIZON == "5m" else f"REPORT_{HORIZON}.md"

# ------------------------------------------------------------------ utils


def log(msg):
    print(f"[{datetime.now(timezone.utc).strftime('%H:%M:%S')}Z] {msg}", flush=True)


def num(x):
    if x is None:
        return None
    if isinstance(x, dict):
        for k in ("value", "price", "px", "amount"):
            if k in x:
                return num(x[k])
        return None
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def to_ts(x):
    if x is None:
        return None
    if isinstance(x, (int, float)) or (isinstance(x, str) and x.isdigit()):
        v = float(x)
        return v / 1000 if v > 1e12 else v
    if isinstance(x, str):
        try:
            return datetime.fromisoformat(x.replace("Z", "+00:00")).timestamp()
        except ValueError:
            return None
    return None


def walk(obj):
    if isinstance(obj, dict):
        yield obj
        for v in obj.values():
            yield from walk(v)
    elif isinstance(obj, list):
        for v in obj:
            yield from walk(v)


def http_json(url, timeout=6):
    req = urllib.request.Request(url, headers={"User-Agent": "btc5m-research"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.load(r)


def append_csv(path, row, header):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    new = not os.path.exists(path)
    with open(path, "a", newline="") as f:
        w = csv.writer(f)
        if new:
            w.writerow(header)
        w.writerow(row)


# ------------------------------------------------------------------ market data


def slug_matches(slug):
    s = slug.lower()
    return all(w in s for w in SLUG_MUST_CONTAIN) and any(w in s for w in SLUG_ANY_OF)


def market_end(m):
    for k in ("endDate", "endTime", "closeTime", "expirationTime",
              "expirationDate", "resolutionTime", "settlementTime"):
        t = to_ts(m.get(k))
        if t:
            return t
    mt = re.search(r"(\d{10})$", m.get("slug", ""))
    if mt:  # slug ending in the window's start time
        return int(mt.group(1)) + WINDOW_SEC
    return None


def find_btc_markets(client):
    found = {}
    sources = []
    for q in SEARCH_QUERIES:
        try:
            sources.append(client.search.query({"query": q}))
        except Exception as e:
            log(f"search '{q}' failed: {e}")
    for params in ({"limit": 200, "active": True}, {"limit": 200}):
        try:
            sources.append(client.markets.list(params))
            break
        except Exception as e:
            log(f"markets.list {params} failed: {e}")
    for src in sources:
        for d in walk(src):
            slug = d.get("slug")
            if isinstance(slug, str) and slug_matches(slug):
                found[slug] = d
    return list(found.values())


def window_slugs(start_ts, tag=None):
    """Polymarket US naming (seen live): event 'btc-updown-5m-2026-11-30-2330z',
    tradeable market inside it 'cpc-btc-updown-5m-2026-11-30-2330z'."""
    tag = tag or SLUG_TAGS[0]
    ev = f"btc-updown-{tag}-" + datetime.fromtimestamp(
        start_ts, timezone.utc).strftime("%Y-%m-%d-%H%M") + "z"
    return ev, "cpc-" + ev


def pick_current(client, now):
    """Return (market_slug, window_end) for the window running now."""
    global SLUG_TAGS
    start = int(now // WINDOW_SEC * WINDOW_SEC)
    for tag in list(SLUG_TAGS):
        ev, mk = window_slugs(start, tag)
        try:
            client.markets.retrieve_by_slug(mk)
            if SLUG_TAGS[0] != tag:            # remember the spelling that works
                SLUG_TAGS = [tag] + [t for t in SLUG_TAGS if t != tag]
            return mk, start + WINDOW_SEC
        except Exception:
            pass
        try:
            event = client.events.retrieve_by_slug(ev)
            for d in walk(event):
                sl = d.get("slug")
                if isinstance(sl, str) and sl.startswith(f"cpc-btc-updown-{tag}-"):
                    return sl, start + WINDOW_SEC
        except Exception:
            pass
    log(f"no {HORIZON} market found for window starting "
        f"{datetime.fromtimestamp(start, timezone.utc):%H:%M}Z (tried {SLUG_TAGS})")
    return None, None


def get_bbo(client, slug):
    try:
        md = client.markets.bbo(slug).get("marketData") or {}
    except Exception as e:
        log(f"bbo failed for {slug}: {e}")
        return None, None, None
    return num(md.get("bestBid")), num(md.get("bestAsk")), num(md.get("lastTradePx"))


def btc_spot():
    """Coinbase spot. Polymarket settles on Chainlink, so this approximates."""
    try:
        return float(http_json("https://api.coinbase.com/v2/prices/BTC-USD/spot")
                     ["data"]["amount"])
    except Exception:
        return None


def btc_candles_1m(n=20):
    """Last n CLOSED 1-minute candles, oldest first:
    dicts with t, open, high, low, close, volume."""
    try:
        raw = http_json("https://api.exchange.coinbase.com/products/BTC-USD/"
                        "candles?granularity=60")
    except Exception:
        return []
    now_min = int(time.time()) // 60 * 60
    rows = [r for r in raw if r[0] < now_min]          # drop the forming candle
    rows = sorted(rows, key=lambda r: r[0])[-n:]
    return [{"t": r[0], "low": r[1], "high": r[2], "open": r[3],
             "close": r[4], "volume": r[5]} for r in rows]


def fee(price, n):
    return FEE_COEF * n * price * (1 - price) * (1 - TAKER_REBATE)


# ------------------------------------------------------------------ strategies
# Each strategy looks at the window once, at `at_sec` seconds in, and returns
# ("UP" | "DOWN", price) or None. Buying DOWN costs (1 - best bid).


def up_cost(c):
    return c["ask"]


def down_cost(c):
    return None if c["bid"] is None else round(1 - c["bid"], 4)


def move_pct(c):
    if not (c["btc_start"] and c["btc"]):
        return None
    return (c["btc"] - c["btc_start"]) / c["btc_start"] * 100


def s_momentum(c):
    """BTC already moved >= 0.05% two minutes in -> follow it, max 70c."""
    m = move_pct(c)
    if m is None:
        return None
    if m >= 0.05 and up_cost(c) and up_cost(c) <= 0.70:
        return "UP", up_cost(c)
    if m <= -0.05 and down_cost(c) and down_cost(c) <= 0.70:
        return "DOWN", down_cost(c)
    return None


def s_late_favorite(c):
    """One minute left, a side priced 80-93c and BTC agrees -> buy the favorite."""
    m = move_pct(c)
    if m is None:
        return None
    u, d = up_cost(c), down_cost(c)
    if u and 0.80 <= u <= 0.93 and m > 0.02:
        return "UP", u
    if d and 0.80 <= d <= 0.93 and m < -0.02:
        return "DOWN", d
    return None


def s_fade(c):
    """Market priced a side >= 75c but BTC has barely moved -> buy the cheap side."""
    m = move_pct(c)
    if m is None or abs(m) > 0.03:
        return None
    u, d = up_cost(c), down_cost(c)
    if u and u >= 0.75 and d and d <= 0.30:
        return "DOWN", d
    if d and d >= 0.75 and u and u <= 0.30:
        return "UP", u
    return None


def s_candles(c):
    """Candle read: 4 of last 5 one-minute candles the same colour, the last
    candle closing near its extreme, volume rising, and price above/below the
    10-candle average -> trade with the trend, max 65c."""
    k = c["candles"]()
    if len(k) < 12:
        return None
    last5, last = k[-5:], k[-1]
    greens = sum(1 for x in last5 if x["close"] > x["open"])
    reds = sum(1 for x in last5 if x["close"] < x["open"])
    sma10 = sum(x["close"] for x in k[-10:]) / 10
    vol_recent = (k[-1]["volume"] + k[-2]["volume"]) / 2
    vol_base = sum(x["volume"] for x in k[-12:-2]) / 10
    rng = last["high"] - last["low"]
    if rng <= 0 or vol_recent < vol_base:
        return None
    close_pos = (last["close"] - last["low"]) / rng     # 1 = closed at high
    m = move_pct(c) or 0
    if greens >= 4 and close_pos >= 0.6 and last["close"] > sma10 and m >= 0:
        u = up_cost(c)
        return ("UP", u) if u and u <= 0.65 else None
    if reds >= 4 and close_pos <= 0.4 and last["close"] < sma10 and m <= 0:
        d = down_cost(c)
        return ("DOWN", d) if d and d <= 0.65 else None
    return None


STRATEGIES = [
    {"name": "momentum", "at_sec": 120 * SCALE, "fn": s_momentum},
    {"name": "late_favorite", "at_sec": 240 * SCALE, "fn": s_late_favorite},
    {"name": "fade", "at_sec": 100 * SCALE, "fn": s_fade},
    {"name": "candles", "at_sec": 125 * SCALE, "fn": s_candles},
]
DECIDE_GRACE_SEC = 30 * SCALE   # a strategy gets this long after at_sec to act

# ------------------------------------------------------------------ scalping
# Buy when the last few 1-minute candles (built from our own 5-second BTC
# samples) all point the same way AND BTC is still pushing that way, then
# SELL before the window ends: take profit, stop loss, or time stop.
# Buying pays the ask; selling receives the bid; a taker fee is paid both ways.

SCALP = {
    "start": 60 * SCALE,        # earliest entry (seconds into window)
    "last_entry": 210 * SCALE,  # latest entry
    "exit_by": 255 * SCALE,     # time stop: sell no matter what
    "tp": 0.06,         # take profit: +6 cents
    "sl": 0.04,         # stop loss: -4 cents
    "candles": 3,       # last N closed 1-min candles must agree
    "lookback": 30,     # ...and BTC moved this many seconds ago -> now
    "min_move": 0.02,   # ...by at least this % in the same direction
    "min_px": 0.30,     # only buy between 30c
    "max_px": 0.70,     # ...and 70c (room to move both ways)
}


def candle_dir(hist, now_ts, n):
    """+1 if the last n closed 1-min candles are all green, -1 if all red."""
    cur = int(now_ts // 60) * 60
    dirs = []
    for k in range(n, 0, -1):
        b0 = cur - 60 * k
        pts = [p for t, p in hist if b0 <= t < b0 + 60]
        if len(pts) < 3:
            return 0
        dirs.append((pts[-1] > pts[0]) - (pts[-1] < pts[0]))
    if all(d == 1 for d in dirs):
        return 1
    if all(d == -1 for d in dirs):
        return -1
    return 0


def scalp_entry(hist, now_ts, into, bid, ask, P=SCALP):
    if not (P["start"] <= into <= P["last_entry"]) or bid is None or ask is None:
        return None
    d = candle_dir(hist, now_ts, P["candles"])
    past = [p for t, p in hist if t <= now_ts - P["lookback"]]
    if d == 0 or not past or not hist:
        return None
    mv = (hist[-1][1] - past[-1]) / past[-1] * 100
    if d == 1 and mv >= P["min_move"] and P["min_px"] <= ask <= P["max_px"]:
        return "UP", ask
    down = round(1 - bid, 4)
    if d == -1 and mv <= -P["min_move"] and P["min_px"] <= down <= P["max_px"]:
        return "DOWN", down
    return None


def scalp_exit(pos, into, bid, ask, P=SCALP):
    """Return (sell_price, reason) or None to keep holding."""
    px = bid if pos["side"] == "UP" else (None if ask is None else round(1 - ask, 4))
    if px is None:
        return None          # nobody to sell to right now
    if px >= pos["price"] + P["tp"] - 1e-9:
        return px, "tp"
    if px <= pos["price"] - P["sl"] + 1e-9:
        return px, "sl"
    if into >= P["exit_by"]:
        return px, "time"
    return None


def scalp_pnl(entry, exit_px, n):
    return n * (exit_px - entry) - fee(entry, n) - fee(exit_px, n)


# ------------------------------------------------------------------ borrowed ideas
# maker_fav   (scienceguy/kalshi_deepbot): rest a BUY limit on the favourite side
#             at 82-93c and wait; filled only if a seller comes down to us.
#             Makers pay no taker fee. Fill = the market later trades/asks at
#             or below our price (so adverse moves are what fill us -- realistic).
# pct_scalp   (james-see/polymarket-scalping-bot): buy the favourite at 40-70c,
#             take profit at +20% of entry, stop at -10%, time stop.
# control_random (yyardi/Meridian's no-edge control): random side at a random
#             time. Any strategy that cannot beat this has no real skill.

MAKER_FAV = {"post_from": 0.5 * WINDOW_SEC, "lo": 0.82, "hi": 0.93,
             "cancel_before": 30 * SCALE}
PCT_SCALP = {"start": 60 * SCALE, "last_entry": 180 * SCALE, "exit_by": 255 * SCALE,
             "lo": 0.40, "hi": 0.70, "tp_pct": 0.20, "sl_pct": 0.10}


def new_extras(window_start):
    rnd = random.Random(int(window_start) * 7 + len(HORIZON))
    return {"maker": None, "maker_done": False, "ps": None, "ps_done": False,
            "ctl_at": rnd.uniform(0.2, 0.9) * WINDOW_SEC,
            "ctl_side": rnd.choice(["UP", "DOWN"]), "ctl_done": False}


def extras_tick(x, into, bid, ask):
    """Advance the borrowed strategies one tick. Returns events:
    ("open", name, side, price, fee)                       -> hold to settlement
    ("closed", name, side, entry, exit_px, why, pnl, fees)  -> sold early"""
    ev = []
    if bid is None or ask is None:
        return ev
    down_cost = round(1 - bid, 4)
    # maker_fav
    M = MAKER_FAV
    if not x["maker_done"]:
        if x["maker"] is None and M["post_from"] <= into < WINDOW_SEC - M["cancel_before"]:
            if M["lo"] <= bid <= M["hi"]:
                x["maker"] = {"side": "UP", "price": bid}
            elif M["lo"] <= round(1 - ask, 4) <= M["hi"]:
                x["maker"] = {"side": "DOWN", "price": round(1 - ask, 4)}
        elif x["maker"] is not None:
            m = x["maker"]
            hit = ask <= m["price"] if m["side"] == "UP" else down_cost <= m["price"]
            if hit:
                ev.append(("open", "maker_fav", m["side"], m["price"], 0.0))
                x["maker_done"] = True
            elif into >= WINDOW_SEC - M["cancel_before"]:
                x["maker_done"] = True            # cancelled, never filled
    # pct_scalp
    P = PCT_SCALP
    if x["ps"] is None and not x["ps_done"] and P["start"] <= into <= P["last_entry"]:
        side, cost = ("UP", ask) if (bid + ask) / 2 >= 0.5 else ("DOWN", down_cost)
        if P["lo"] <= cost <= P["hi"]:
            x["ps"] = {"side": side, "price": cost}
    elif x["ps"] is not None:
        ps = x["ps"]
        px = bid if ps["side"] == "UP" else round(1 - ask, 4)
        why = ("tp" if px >= ps["price"] * (1 + P["tp_pct"]) else
               "sl" if px <= ps["price"] * (1 - P["sl_pct"]) else
               "time" if into >= P["exit_by"] else None)
        if why:
            pnl = round(scalp_pnl(ps["price"], px, CONTRACTS), 4)
            fees = round(fee(ps["price"], CONTRACTS) + fee(px, CONTRACTS), 4)
            ev.append(("closed", "pct_scalp", ps["side"], ps["price"], px, why, pnl, fees))
            x["ps"], x["ps_done"] = None, True
    # control_random
    if not x["ctl_done"] and into >= x["ctl_at"]:
        cost = ask if x["ctl_side"] == "UP" else down_cost
        if 0.02 <= cost <= 0.98:
            ev.append(("open", "control_random", x["ctl_side"], cost, fee(cost, CONTRACTS)))
        x["ctl_done"] = True
    return ev


# ------------------------------------------------------------------ fair value
# Professional approach: estimate the TRUE chance that BTC finishes above the
# window's start price, from (a) how far it is now, (b) time left and
# (c) how much BTC has been moving lately. Buy only when the market price is
# cheaper than that chance by more than `edge` (after fees). Hold to the end.

FAIR = {"start": 60 * SCALE, "stop": WINDOW_SEC - 30, "edge": 0.03, "vol_window": 600,
        "min_px": 0.05, "max_px": 0.95}
# Run two settings side by side so live paper data shows which holds up.
FAIR_VARIANTS = {"fair_03": dict(FAIR, edge=0.03), "fair_10": dict(FAIR, edge=0.10),
                 # Dec 2 idea from data: model signal only on the favourite side
                 "fair_fav": dict(FAIR, edge=0.03, min_px=0.50)}


def norm_cdf(x):
    import math
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))


def vol_per_sec(hist, now_ts, window):
    """Std-dev of log BTC returns per second over the recent window."""
    import math
    pts = [(t, p) for t, p in hist if t >= now_ts - window]
    if len(pts) < 30:
        return None
    var = dt_sum = 0.0
    for (t0, p0), (t1, p1) in zip(pts, pts[1:]):
        dt = t1 - t0
        if dt <= 0 or p0 <= 0:
            continue
        r = math.log(p1 / p0)
        var += r * r
        dt_sum += dt
    return math.sqrt(var / dt_sum) if dt_sum else None


def fair_up_prob(btc_start, btc, into, sigma):
    import math
    left = max(WINDOW_SEC - into, 1)
    if not (btc_start and btc and sigma):
        return None
    d = math.log(btc / btc_start)
    return norm_cdf(d / (sigma * math.sqrt(left)))


def fair_entry(hist, now_ts, into, btc_start, bid, ask, P=FAIR):
    if not (P["start"] <= into <= P["stop"]) or not hist:
        return None
    sigma = vol_per_sec(hist, now_ts, P["vol_window"])
    p = fair_up_prob(btc_start, hist[-1][1], into, sigma)
    if p is None:
        return None
    if ask is not None and P["min_px"] <= ask <= P["max_px"]:
        if p - ask - fee(ask, 1) >= P["edge"]:
            return "UP", ask, p
    if bid is not None:
        d = round(1 - bid, 4)
        if P["min_px"] <= d <= P["max_px"] and (1 - p) - d - fee(d, 1) >= P["edge"]:
            return "DOWN", d, p
    return None

# ------------------------------------------------------------------ LIVE trading
# Real money. OFF unless the repo variable LIVE_TRADING is "on" AND the API
# key secrets exist. Every order is a LIMIT order with IMMEDIATE_OR_CANCEL at
# the price we saw, so it can never fill at a worse price -- it fills or dies.

LIVE = {
    "strategy": "fair_03",      # only this strategy trades for real
    "contracts": 1,             # size per trade
    "daily_loss_limit": 10.0,   # stop for the day (US Eastern) after -$10
}
LIVE_FILE = os.path.join(DATA_DIR, "live_trades.csv")
LIVE_HEADER = ["et_date", "window_end_utc", "slug", "side", "contracts",
               "cost", "fee_est", "up_won", "pnl"]


def et_date(ts=None):
    from datetime import timedelta
    # US Eastern without extra packages: UTC-5 (close enough for a daily cap)
    return (datetime.fromtimestamp(ts or time.time(), timezone.utc)
            - timedelta(hours=5)).strftime("%Y-%m-%d")


def live_wanted():
    return (os.environ.get("LIVE_TRADING", "").strip().lower() == "on"
            and os.environ.get("POLYMARKET_KEY_ID")
            and os.environ.get("POLYMARKET_SECRET_KEY"))


def live_client():
    from polymarket_us import PolymarketUS
    return PolymarketUS(key_id=os.environ["POLYMARKET_KEY_ID"],
                        secret_key=os.environ["POLYMARKET_SECRET_KEY"])


def live_pnl_today(open_positions):
    """Settled P&L today, minus the full cost of anything still open
    (worst case), so the daily cap can never be overshot."""
    total, today = 0.0, et_date()
    if os.path.exists(LIVE_FILE):
        with open(LIVE_FILE) as f:
            for r in csv.DictReader(f):
                if r["et_date"] == today and r["pnl"] not in ("", None):
                    total += float(r["pnl"])
    for p in open_positions:
        total -= p["cost"] * p["n"] + p["fee"]
    return total


def _ioc(lc, slug, intent, px, n):
    body = {
        "marketSlug": slug,
        "type": "ORDER_TYPE_LIMIT",
        "price": {"value": f"{px:.2f}", "currency": "USD"},
        "quantity": n,
        "intent": intent,
        "tif": "TIME_IN_FORCE_IMMEDIATE_OR_CANCEL",
        "manualOrderIndicator": "MANUAL_ORDER_INDICATOR_AUTOMATIC",
        "synchronousExecution": True,
        "maxBlockTime": "3",
    }
    resp = lc.orders.create(body)
    filled, avg = 0.0, None
    for e in resp.get("executions") or []:
        o = e.get("order") or {}
        q, a = num(o.get("cumQuantity")), num(o.get("avgPx"))
        if q is not None:
            filled = max(filled, q)
        if a:
            avg = a
    return filled, avg


def live_buy(lc, slug, side, cost, n):
    """Limit IOC buy at the price we saw -- fills at that price or better, or
    is cancelled. Returns (filled_qty, cost_per_contract, note).

    Live fills on Dec 1 showed BUY_SHORT prices are quoted on the YES side:
    BUY_SHORT at YES price p == sell Yes at >= p == pay at most (1 - p) for
    Down. So for Down we send p = 1 - cost, which caps what we pay at `cost`."""
    if side == "UP":
        filled, avg = _ioc(lc, slug, "ORDER_INTENT_BUY_LONG", cost, n)
        return filled, (avg or cost) if filled else None, "long"
    filled, avg = _ioc(lc, slug, "ORDER_INTENT_BUY_SHORT", 1 - cost, n)
    if filled:
        if avg is None:
            paid = cost
        else:  # avgPx may be quoted either way; take the one near our cost
            paid = avg if abs(avg - cost) <= abs((1 - avg) - cost) else 1 - avg
        return filled, round(paid, 4), "short"
    return 0.0, None, "no_fill"


def live_try(lc, slug, end, side, price, live_open):
    try:
        if live_pnl_today(live_open) <= -LIVE["daily_loss_limit"]:
            log("LIVE daily loss limit reached -- no more live trades today.")
            return live_open
        n = LIVE["contracts"]
        filled, paid, note = live_buy(lc, slug, side, price, n)
        if filled:
            live_open.append({"slug": slug, "end": end, "side": side, "n": filled,
                              "cost": paid, "fee": fee(paid, filled)})
            log(f"LIVE BUY {side} {filled:g} @ {paid:.2f} ({note})")
        else:
            log(f"LIVE order not filled at {price:.2f} (cancelled, no cost)")
    except Exception as e:
        log(f"LIVE order error: {type(e).__name__}: {str(e)[:120]}")
    return live_open


def live_settle(client, live_open, now):
    still = []
    for p in live_open:
        if now <= p["end"] + 60:
            still.append(p)
            continue
        up_won, method = resolve_outcome(client, {"slug": p["slug"]})
        if up_won is None and now < p["end"] + 900:
            still.append(p)
            continue
        won = None if up_won is None else up_won == (p["side"] == "UP")
        pnl = "" if won is None else round(
            (p["n"] if won else 0) - p["n"] * p["cost"] - p["fee"], 4)
        append_csv(LIVE_FILE, [et_date(p["end"]),
                               datetime.fromtimestamp(p["end"], timezone.utc).isoformat(),
                               p["slug"], p["side"], p["n"], p["cost"],
                               round(p["fee"], 4), up_won, pnl], LIVE_HEADER)
        log(f"LIVE SETTLED {p['side']} @ {p['cost']:.2f} -> "
            f"{'WIN' if won else 'LOSS' if won is False else '?'} pnl={pnl}")
    return still


# ------------------------------------------------------------------ settlement

TRADE_HEADER = ["window_end_utc", "strategy", "slug", "side", "entry_price",
                "contracts", "fee", "seconds_in", "btc_start", "btc_entry",
                "btc_end", "up_won", "won", "pnl", "method"]


def resolve_outcome(client, pos):
    try:
        s = num(client.markets.settlement(pos["slug"]).get("settlement"))
    except Exception:
        s = None
    if s is not None and 0 <= s <= 1:
        return s >= 0.5, "settlement"
    try:  # bbo carries settlementPx (long side) once the market settles
        sp = num((client.markets.bbo(pos["slug"]).get("marketData") or {})
                 .get("settlementPx"))
    except Exception:
        sp = None
    if sp is not None and 0 <= sp <= 1:
        return sp >= 0.5, "settlementPx"
    if pos.get("btc_end") and pos.get("btc_start"):
        return pos["btc_end"] > pos["btc_start"], "approx_btc"
    return None, "unknown"


def record_trade(pos, up_won, method):
    won = None if up_won is None else (up_won == (pos["side"] == "UP"))
    pnl = "" if won is None else round(
        (pos["n"] if won else 0) - pos["n"] * pos["price"] - pos["fee"], 4)
    append_csv(TRADES_FILE, [
        datetime.fromtimestamp(pos["end"], timezone.utc).isoformat(),
        pos["strategy"], pos["slug"], pos["side"], pos["price"], pos["n"],
        round(pos["fee"], 4), pos["seconds_in"], pos["btc_start"],
        pos["btc_entry"], pos.get("btc_end"), up_won, won, pnl, method],
        TRADE_HEADER)
    log(f"SETTLED [{pos['strategy']}] {pos['side']} @ {pos['price']:.2f} -> "
        f"{'WIN' if won else 'LOSS' if won is False else '?'} pnl={pnl} ({method})")


# ------------------------------------------------------------------ commands


def cmd_inspect(client):
    now = time.time()
    try:   # list every BTC up/down slug the search can see (to learn naming)
        seen = sorted({m["slug"] for m in find_btc_markets(client)})
        print(f"BTC up/down slugs seen ({len(seen)}):")
        for sl in seen[:40]:
            print("   ", sl)
    except Exception as e:
        print("slug scan error:", e)
    slug, end = pick_current(client, now)
    print(f"Current market: {slug}  ({(end or now) - now:.0f}s left)")
    if slug:
        cands = [slug, slug.replace("cpc-", "", 1)]
        try:
            m = client.markets.retrieve_by_slug(slug)
            print("Raw market:", json.dumps(m, default=str)[:3000])
            for d in walk(m):
                for k in ("id", "ticker", "symbol", "marketSlug", "instrumentId"):
                    v = d.get(k)
                    if isinstance(v, (str, int)) and str(v) not in cands:
                        cands.append(str(v))
        except Exception as e:
            print("retrieve error:", e)
        for c in cands[:8]:
            for name, fn in (("bbo", client.markets.bbo), ("book", client.markets.book)):
                try:
                    print(f"OK {name}({c}):", json.dumps(fn(c), default=str)[:800])
                except Exception as e:
                    print(f"{name}({c}) error:", e)
    _, prev = window_slugs(int(now // WINDOW_SEC * WINDOW_SEC) - WINDOW_SEC)
    try:
        print(f"Settlement {prev}:", json.dumps(client.markets.settlement(prev),
                                                default=str)[:800])
    except Exception as e:
        print("settlement error:", e)
    print("BTC spot:", btc_spot(), "| candles:", len(btc_candles_1m()))


def cmd_run(client, minutes=None):
    deadline = time.time() + minutes * 60 if minutes else None
    if deadline and WINDOW_SEC > 300:
        # the loop stops at the first window end after the deadline; leave room
        # so a 1h window cannot push the job past GitHub's 6-hour limit
        deadline -= WINDOW_SEC - 300
    log(f"Paper trading started ({len(STRATEGIES) + 4 + len(FAIR_VARIANTS)} strategies, {HORIZON}) -- NO real orders.")
    slug = end = btc_start = None
    late_join = False
    decided, positions, pending = set(), [], []
    hist, scalp, scalp_done, fair_done = [], None, False, set()
    xs = new_extras(0)
    lc, live_open = None, []
    if live_wanted() and HORIZON == "5m":
        try:
            lc = live_client()
            lc.account.balances()          # auth check (amount never printed)
            log(f"LIVE trading ON: {LIVE['strategy']}, {LIVE['contracts']} contract(s), "
                f"daily loss limit ${LIVE['daily_loss_limit']:.0f}")
        except Exception as e:
            lc = None
            log(f"LIVE disabled -- API key problem: {type(e).__name__}")
    else:
        log("LIVE trading OFF (paper only).")

    while True:
        now = time.time()

        if slug is None or now >= end:
            if scalp:            # never got out: held to settlement
                positions.append(scalp)
                scalp = None
            if xs.get("ps") and slug:   # pct_scalp never got out: settles
                positions.append({"strategy": "pct_scalp", "slug": slug, "end": end,
                                  "side": xs["ps"]["side"], "price": xs["ps"]["price"],
                                  "n": CONTRACTS, "fee": fee(xs["ps"]["price"], CONTRACTS),
                                  "seconds_in": 0, "btc_start": btc_start, "btc_entry": None})
            if positions:
                btc_end = btc_spot()
                for p in positions:
                    p["btc_end"] = btc_end
                pending.extend(positions)
                positions = []
            if deadline and now >= deadline:
                break
            slug, end = pick_current(client, now)
            if not slug:
                log(f"No BTC {HORIZON} market found; retry in 20s.")
                time.sleep(20)
                continue
            late_join = now - (end - WINDOW_SEC) > 15
            btc_start = None if late_join else btc_spot()
            decided = set()
            cache = {}
            scalp_done, fair_done = False, set()
            xs = new_extras(end - WINDOW_SEC)
            log(f"Window {slug} ends in {end - now:.0f}s"
                f"{' (joined late, watching only)' if late_join else ''}")

        bid, ask, last = get_bbo(client, slug)
        btc = btc_spot()
        into = now - (end - WINDOW_SEC)
        day = datetime.now(timezone.utc).strftime("%Y-%m-%d")
        append_csv(os.path.join(DATA_DIR, f"ticks-{day}.csv"),
                   [datetime.now(timezone.utc).isoformat(timespec="seconds"),
                    slug, round(into), btc, bid, ask, last],
                   ["utc", "slug", "seconds_in", "btc", "bid", "ask", "last"])

        if not late_join:
            ctx = {"btc_start": btc_start, "btc": btc, "bid": bid, "ask": ask,
                   "into": into,
                   "candles": lambda: cache.setdefault("k", btc_candles_1m())}
            for s in STRATEGIES:
                if s["name"] in decided or into < s["at_sec"]:
                    continue
                if into > s["at_sec"] + DECIDE_GRACE_SEC:
                    decided.add(s["name"])
                    continue
                try:
                    sig = s["fn"](ctx)
                except Exception as e:
                    log(f"strategy {s['name']} error: {e}")
                    sig = None
                if sig:
                    side, price = sig
                    positions.append({
                        "strategy": s["name"], "slug": slug, "end": end,
                        "side": side, "price": price, "n": CONTRACTS,
                        "fee": fee(price, CONTRACTS), "seconds_in": round(into),
                        "btc_start": btc_start, "btc_entry": btc})
                    decided.add(s["name"])
                    log(f"PAPER BUY [{s['name']}] {side} {CONTRACTS} @ {price:.2f}")

        if btc:
            hist.append((now, btc))
            hist[:] = [h for h in hist if h[0] > now - 600]
        if not late_join and btc:
            if scalp is None and not scalp_done:
                sig = scalp_entry(hist, now, into, bid, ask)
                if sig:
                    side, price = sig
                    scalp = {"strategy": "scalp", "slug": slug, "end": end,
                             "side": side, "price": price, "n": CONTRACTS,
                             "fee": fee(price, CONTRACTS), "seconds_in": round(into),
                             "btc_start": btc_start, "btc_entry": btc}
                    log(f"PAPER BUY [scalp] {side} {CONTRACTS} @ {price:.2f}")
            for fname, FP in FAIR_VARIANTS.items():
                if fname in fair_done or not btc_start:
                    continue
                fs = fair_entry(hist, now, into, btc_start, bid, ask, FP)
                if fs:
                    side, price, p = fs
                    positions.append({
                        "strategy": fname, "slug": slug, "end": end,
                        "side": side, "price": price, "n": CONTRACTS,
                        "fee": fee(price, CONTRACTS), "seconds_in": round(into),
                        "btc_start": btc_start, "btc_entry": btc})
                    fair_done.add(fname)
                    log(f"PAPER BUY [{fname}] {side} @ {price:.2f} (model {p:.2f})")
                    if lc and fname == LIVE["strategy"]:
                        live_open = live_try(lc, slug, end, side, price, live_open)
            if scalp is not None:
                ex = scalp_exit(scalp, into, bid, ask)
                if ex:
                    px, why = ex
                    pnl = round(scalp_pnl(scalp["price"], px, scalp["n"]), 4)
                    append_csv(TRADES_FILE, [
                        datetime.fromtimestamp(end, timezone.utc).isoformat(),
                        "scalp", slug, scalp["side"], scalp["price"], scalp["n"],
                        round(fee(scalp["price"], scalp["n"]) + fee(px, scalp["n"]), 4),
                        scalp["seconds_in"], btc_start, scalp["btc_entry"], btc,
                        "", pnl > 0, pnl, f"sold_{why}@{px:.2f}"], TRADE_HEADER)
                    log(f"PAPER SELL [scalp] {scalp['side']} @ {px:.2f} ({why}) pnl={pnl}")
                    scalp, scalp_done = None, True

        if not late_join:
            for e in extras_tick(xs, into, bid, ask):
                if e[0] == "open":
                    _, name, side, price, f = e
                    positions.append({"strategy": name, "slug": slug, "end": end,
                                      "side": side, "price": price, "n": CONTRACTS,
                                      "fee": f, "seconds_in": round(into),
                                      "btc_start": btc_start, "btc_entry": btc})
                    log(f"PAPER BUY [{name}] {side} {CONTRACTS} @ {price:.2f}")
                else:
                    _, name, side, entry, px, why, pnl, fees = e
                    append_csv(TRADES_FILE, [
                        datetime.fromtimestamp(end, timezone.utc).isoformat(),
                        name, slug, side, entry, CONTRACTS, fees, "", btc_start, "",
                        btc, "", pnl > 0, pnl, f"sold_{why}@{px:.2f}"], TRADE_HEADER)
                    log(f"PAPER SELL [{name}] {side} @ {px:.2f} ({why}) pnl={pnl}")

        live_open = live_settle(client, live_open, now)

        for p in pending[:]:
            if now > p["end"] + 60:
                up_won, method = resolve_outcome(client, p)
                if method != "unknown" or now > p["end"] + 600:
                    record_trade(p, up_won, method)
                    pending.remove(p)

        time.sleep(POLL_SEC)

    # Finish settling before exit (max ~3 minutes).
    stop = time.time() + 240
    while pending and time.time() < stop:
        time.sleep(15)
        for p in pending[:]:
            if time.time() > p["end"] + 20:
                up_won, method = resolve_outcome(client, p)
                if method != "unknown" or time.time() > stop - 15:
                    record_trade(p, up_won, method)
                    pending.remove(p)
    stop = time.time() + 240
    while live_open and time.time() < stop:
        time.sleep(15)
        live_open = live_settle(client, live_open, time.time())
    log("Run finished.")


def cmd_report():
    lines = [f"# BTC {HORIZON} paper trading report", "",
             f"Updated: {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M')} UTC",
             "", "Paper money only. No real orders.", ""]
    rows = []
    if os.path.exists(TRADES_FILE):
        with open(TRADES_FILE) as f:
            rows = [r for r in csv.DictReader(f) if r["pnl"] != ""]
    if not rows:
        lines.append("No settled trades yet.")
    else:
        lines += ["| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |",
                  "|---|---|---|---|---|---|---|---|"]
        names = sorted({r["strategy"] for r in rows})
        for name in names + ["ALL"]:
            rs = rows if name == "ALL" else [r for r in rows if r["strategy"] == name]
            n = len(rs)
            wins = sum(r["won"] == "True" for r in rs)
            pnl = sum(float(r["pnl"]) for r in rs)
            cost = sum(float(r["entry_price"]) * float(r["contracts"]) for r in rs)
            be = sum(float(r["entry_price"]) for r in rs) / n
            streak = cur = 0
            for r in rs:
                cur = cur + 1 if r["won"] == "False" else 0
                streak = max(streak, cur)
            w = [float(r["pnl"]) for r in rs if float(r["pnl"]) > 0]
            l = [float(r["pnl"]) for r in rs if float(r["pnl"]) <= 0]
            aw = sum(w) / len(w) if w else 0
            al = sum(l) / len(l) if l else 0
            be_txt = "n/a" if name in ("scalp", "pct_scalp", "ALL") else f"{be:.1%}"
            lines.append(f"| {name} | {n} | {wins / n:.1%} | {be_txt} | "
                         f"{pnl:+.2f} | {pnl / n:+.3f} | {aw:+.2f} / {al:+.2f} | {streak} |")
        lines += ["", "**How to read:** a strategy is only interesting if its win rate "
                  "beats its break-even AND it has 200+ trades. Fewer trades = luck. "
                  "Scalp: judge by $ per trade (it sells early, so break-even does not apply).",
                  "", "See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings."]
    if os.path.exists(LIVE_FILE):
        with open(LIVE_FILE) as f:
            lv = [r for r in csv.DictReader(f) if r["pnl"] not in ("", None)]
        if lv:
            tot = sum(float(r["pnl"]) for r in lv)
            w = sum(float(r["pnl"]) > 0 for r in lv)
            days = {}
            for r in lv:
                days[r["et_date"]] = days.get(r["et_date"], 0) + float(r["pnl"])
            lines += ["", "## LIVE (real money)", "",
                      f"Trades: {len(lv)} | Win rate: {w / len(lv):.0%} | "
                      f"Total P&L: ${tot:+.2f}", "", "| Day (ET) | P&L |", "|---|---|"]
            lines += [f"| {d} | {v:+.2f} |" for d, v in sorted(days.items())]
    text = "\n".join(lines) + "\n"
    with open(REPORT_FILE, "w") as f:
        f.write(text)
    print(text)


def main():
    args = sys.argv[1:]
    cmd = args[0] if args else "run"
    if cmd == "report":
        return cmd_report()
    from polymarket_us import PolymarketUS
    client = PolymarketUS()
    if cmd == "inspect":
        cmd_inspect(client)
    elif cmd == "run":
        minutes = None
        if "--minutes" in args:
            minutes = float(args[args.index("--minutes") + 1])
        try:
            cmd_run(client, minutes)
        except KeyboardInterrupt:
            log("Stopped.")
    else:
        print(__doc__)


if __name__ == "__main__":
    main()
