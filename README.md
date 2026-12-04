# Thursday 3 December 2026: illustrated world front page — 32 sourced stories, 7 continents, Kyiv mall strike, November past 2°C, Huang admits chip smuggling

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/mlzl1426/makefun-news-image-1203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/mlzl1426/makefun-news-image-1203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

One image summing up the world's news of Thursday 3 December 2026, drawn as a
newspaper front page: a Kyiv shopping-mall hero scene, feature panels on the
record El Niño and Jensen Huang's Senate hearing, and 29 numbered story cards
plus a numbers box and an "also today" ticker.

Every story happened, or was first reported, on 3 December 2026 in some time
zone, and each card names its source (AP, Reuters, BBC, AFP, UN, NASA and
others). Coverage spans Europe, Asia, the Middle East, Africa, the Americas,
Oceania, global science and Antarctica.

## How it is built

- `stories.py` — the 32 verified stories, ticker briefs and region counts.
- `draw_entry.py` — draws the 1024x1024 front page with Pillow into
  `entry.png` (deterministic: the same input gives the same bytes).
- `main.py` — the entry program; it copies `entry.png` to the output
  directory using only the Python standard library.

Regenerate the image locally with `python3 draw_entry.py`, then run the entry
with `MAKEFUN_OUTPUT_DIR=out python3 main.py`.
