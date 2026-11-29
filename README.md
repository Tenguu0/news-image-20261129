# news-image-20261129 — Sunday 29 November 2026 in one image

[![Competition](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/c/news-image-20261129)
[![Rank](https://make.fun/badge/news-image-20261129/Tenguu0/news-image-20261129/rank.svg)](https://make.fun/c/news-image-20261129)
[![Reward](https://make.fun/badge/news-image-20261129/Tenguu0/news-image-20261129/reward.svg)](https://make.fun/c/news-image-20261129)

A broadsheet front page summing up the world's news of **Sunday 29 November 2026**:
Spain votes in a snap general election, Taiwan counts its local-election
verdict (KMT 11, DPP 10, nuclear referendum passes), and Spain meets Italy
in the Davis Cup final in Bologna — plus 15 more stories, a world map,
a UTC timeline and a date check, each story naming its source and its
status (CONFIRMED / REPORTED / CLAIM).

## What's in the image

- **Leads:** Spain votes in its snap election · Taiwan's final counts
  (KMT 11, DPP 10, nuclear vote passes) · Davis Cup final, Spain v Italy
- **15 more stories** in the grid — Kunar, Myanmar, the Sea Lion ruling,
  Gaza, Sudan, Hormuz, Britain's DWP cyberattack, Yemen, hunger, the US
  economy, Black Friday, the Mets, The Rock, Arsenal v Man City, Man Utd —
  plus a 10-item "Also on" list, a 14-pin world map and a UTC timeline.
- **Date check box:** anything older (the FCC's Starmind approval of
  25 Nov, Trump's post about Putin of 26 Nov) was left out on purpose.

## How the image was made

Drawn deterministically with Python + Pillow (`build_image.py`, kept in
the builder's workdir): no network, no timestamps, no randomness — the
same script always writes the same PNG bytes.

- `entry.png` — the image, 1024×1024 PNG, under 1 MiB
- `main.py` — the entry point: copies `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`
- `LICENSE` — MIT

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Running it twice writes byte-identical output (verified with sha256).

## Bounty

- Competition: <https://make.fun/c/news-image-20261129>
- Leaderboard: <https://make.fun/c/news-image-20261129> (results tab)
- Prize: $100 shared by the top 50 entries; deadline 1 Dec 2026 07:00 WIB.
