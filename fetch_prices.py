"""Run this on YOUR PC to build data/puzzles.json from REAL prices.

    pip install yfinance
    python tools/fetch_prices.py


Reads every event in data/events.json, downloads daily closes (about 126
trading days up to the decision date, then the next 20), and writes
data/puzzles.json. It prints each event's real 1-month move so you can check
that the "why" text matches what actually happened.
"""
import json, pathlib, datetime as dt
import yfinance as yf

PRE_DAYS, POST_DAYS = 126, 20
root = pathlib.Path(__file__).resolve().parent.parent
events = json.loads((root / "data" / "events.json").read_text())
puzzles, failed = [], []

for e in events:
    d = dt.date.fromisoformat(e["date"])
    try:
        hist = yf.Ticker(e["ticker"]).history(
            start=d - dt.timedelta(days=220), end=d + dt.timedelta(days=45), auto_adjust=True)
        closes = hist["Close"].dropna()
        dates = [i.date() for i in closes.index]
        k = max(i for i, x in enumerate(dates) if x <= d)  # decision day
        pre = closes.iloc[k - PRE_DAYS + 1:k + 1].tolist()
        post = closes.iloc[k + 1:k + 1 + POST_DAYS].tolist()
        assert len(pre) == PRE_DAYS and len(post) == POST_DAYS, "not enough trading days"
    except Exception as err:
        failed.append(f'{e["id"]}: {err}')
        continue
    base = pre[0]
    puzzles.append({**e,
        "pre": [round(v / base * 100, 3) for v in pre],
        "post": [round(v / base * 100, 3) for v in post],
        "approximate": False})
    day1 = post[0] / pre[-1] - 1
    month = post[-1] / pre[-1] - 1
    print(f'{e["id"]:12} next day {day1:+6.1%}   1 month {month:+6.1%}  {"UP" if month > 0 else "DOWN"}')

(root / "data" / "puzzles.json").write_text(json.dumps(puzzles))
ups = sum(p["post"][-1] > p["pre"][-1] for p in puzzles)
print(f"\nwrote {len(puzzles)} puzzles ({ups} up, {len(puzzles) - ups} down)")
if failed:
    print("FAILED (fix the ticker/date or remove these):\n  " + "\n  ".join(failed))

# put the new data into the game
import subprocess, sys as _sys
subprocess.run([_sys.executable, str(pathlib.Path(__file__).resolve().parent / "update_data.py")], check=True)
