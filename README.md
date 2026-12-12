# Bull or Bear

**Read the news. Call the market. Bet on it.**

![Bull or Bear](assets/thumbnail.png)

A daily stock market game. Every day, everyone gets the same 5 real stock charts with the company and dates hidden. Read the real news headline from that day, call **Bull** (up) or **Bear** (down), and bet part of your $1,000. Then watch the next month play out and find out what really happened.

## How to play

1. Look at the mystery stock's last 6 months.
2. Read the news from that day (company name hidden).
3. Pick Bull or Bear and choose your bet. Your bet moves 3× as much as the stock, and you can't lose more than you bet.
4. After 5 charts, share your result, keep your streak going, or play past puzzles.

On a computer: ↑ for Bull, ↓ for Bear, Enter to bet.

## Run it

Open `index.html` in any browser. That's it: the whole game, its price data and its font are in that one file. No install, no server, no build step, no API keys, and it works offline.

To host it with GitHub Pages: **Settings → Pages → Deploy from a branch → `main` / root**.

## Project layout

| Path | What it is |
|---|---|
| `index.html` | **The game.** Everything is in this one file |
| `data/events.json` | All events: ticker, date, news clue, headline and explanation |
| `data/puzzles.json` | Events with real price data (a copy of what's inside `index.html`) |
| `tools/build_real_data.py` | Rebuilds the price data from historical datasets and updates `index.html` |
| `tools/fetch_prices.py` | Alternative: rebuilds the price data with `yfinance` and updates `index.html` |
| `tools/update_data.py` | Copies `data/puzzles.json` into `index.html` |

You only need the tools to change the price data. To change the game, edit `index.html` directly.

## Built with

One self-contained HTML file with plain CSS and JavaScript (no frameworks, no dependencies), hand-drawn SVG charts, localStorage for streaks and stats, and the Web Audio API for sounds. Data scripts are in Python.

## Data

Charts use real daily closing prices, adjusted for stock splits, from these public datasets:

- [Pubmarks/datasets](https://github.com/Pubmarks/datasets)
- [yennanliu/finance_data](https://github.com/yennanliu/finance_data)

Prices are shown as % change, not dollar amounts, so the price level can't give the company away. Play money only, not financial advice.

The [Archivo](https://github.com/Omnibus-Type/Archivo) font is built into the page under the SIL Open Font License 1.1.
