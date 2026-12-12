"""Builds data/puzzles.json from real daily closes in local CSV files.

Sources (public GitHub datasets, originally from Yahoo Finance, split-adjusted):
  pubmarks/datasets   data/stocks/<TICKER>/<YEAR>/ohlcv.csv
  yennanliu/finance_data   data/prices/<ticker>.csv
Only events with real data are written; the rest are listed as skipped.

    git clone --depth 1 https://github.com/Pubmarks/datasets ../pubmarks-datasets
    git clone --depth 1 https://github.com/yennanliu/finance_data ../finance_data
    python tools/build_real_data.py

"""
import csv, json, pathlib, datetime as dt, glob, sys

PRE, POST = 126, 20
root = pathlib.Path(__file__).resolve().parent.parent
PUB = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else root.parent / "pubmarks-datasets" / "data" / "stocks"
YFD = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else root.parent / "finance_data" / "data" / "prices"
ALIAS = {}

def closes(ticker):
    t = ALIAS.get(ticker, ticker)
    rows = []
    for f in sorted(glob.glob(str(PUB / t / "*" / "ohlcv.csv"))):
        rows += [(r["date"], float(r["close"])) for r in csv.DictReader(open(f))]
    f = YFD / f"{t.lower()}.csv"
    if not rows and f.exists():
        rows = [(r["date"], float(r["close"])) for r in csv.DictReader(open(f))]
    return sorted(set(rows))

events = json.loads((root / "data/events.json").read_text())
out, skipped = [], []
for e in events:
    rows = closes(e["ticker"])
    k = max((i for i, (d, _) in enumerate(rows) if d <= e["date"]), default=None)
    if k is None or k - PRE + 1 < 0 or k + POST >= len(rows) or rows[k][0] < e["date"][:8]:
        skipped.append(e["id"]); continue
    # make sure there is no gap in the data around the decision date
    assert (dt.date.fromisoformat(e["date"]) - dt.date.fromisoformat(rows[k][0])).days < 5, e["id"]
    pre = [c for _, c in rows[k - PRE + 1:k + 1]]
    post = [c for _, c in rows[k + 1:k + 1 + POST]]
    base = pre[0]
    out.append({**e, "pre": [round(v / base * 100, 3) for v in pre],
                "post": [round(v / base * 100, 3) for v in post], "approximate": False})
    print(f'{e["id"]:11} {rows[k][0]}  next day {post[0]/pre[-1]-1:+6.1%}  1 month {post[-1]/pre[-1]-1:+6.1%}')
(root / "data/puzzles.json").write_text(json.dumps(out))
ups = sum(p["post"][-1] > p["pre"][-1] for p in out)
print(f"\n{len(out)} real puzzles ({ups} up, {len(out)-ups} down). Skipped {len(skipped)}: {' '.join(skipped)}")

# put the new data into the game
import subprocess, sys as _sys
subprocess.run([_sys.executable, str(pathlib.Path(__file__).resolve().parent / "update_data.py")], check=True)
