"""Copies data/puzzles.json into index.html (between the PUZZLES-START and PUZZLES-END markers).

You only need this after changing the price data:
    python tools/update_data.py
The game itself needs nothing: just open index.html.
"""
import pathlib, re
root = pathlib.Path(__file__).resolve().parent.parent
page = root / "index.html"
html = page.read_text(encoding="utf-8")
data = (root / "data" / "puzzles.json").read_text(encoding="utf-8").strip()
new, n = re.subn(r"/\*PUZZLES-START\*/.*?/\*PUZZLES-END\*/", lambda m: "/*PUZZLES-START*/" + data + "/*PUZZLES-END*/", html, flags=re.S)
assert n == 1, "markers not found in index.html"
page.write_text(new, encoding="utf-8")
print("updated index.html")
