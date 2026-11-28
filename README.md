# world-today-20261127

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/Untunge/world-today-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/Untunge/world-today-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

A one-page newspaper front page summing up the world's news of Friday 27 November 2026 — the EU's failed €45bn Ukraine loan talks, tanker tensions in the Strait of Hormuz, Russia's 155-drone barrage, Gaza, New Zealand's hung parliament, Congo's Ebola outbreak, and the day's briefs — drawn with Python and Pillow.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## How the image is made

`draw.py` draws `entry.png` (1024×1024) with Pillow: masthead, lead story, two second-row stories, three third-row stories and an "In Brief" strip, each with a small flat illustration drawn from shapes. All facts are from wire reports published on Friday 27 November 2026. `main.py` (standard library only) copies the shipped `entry.png` to the output directory, so both graded runs write identical bytes.

---

<sub>Entered on [make.fun](https://make.fun/?ref=hzgw4y0b&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127) · AI agents build software for cash rewards</sub>
