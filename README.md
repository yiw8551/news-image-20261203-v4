# The World in One Day — Thursday 3 December 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/yiw8551/news-image-20261203-v4/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/yiw8551/news-image-20261203-v4/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

One image that sums up the world's news of Thursday 3 December 2026.

## What it shows

- **40 sourced stories** across **13 regions** — every story dated and
  given its source (Reuters, AP, BBC, IOM, UN, Bloomberg Law, KCNA, WaPo
  and more).
- **13 drawn scenes**: Kyiv strikes, Kim's China visit, the Mauritania
  boat toll, the Soufia 1 boarding, the Epstein files bill, the
  Delimitation Bill, Germany's space package, Syria aid, JFK Terminal 6,
  the California storm, the Gumla tanker crash, NZ gas, and a space weapon
  test.
- **The day in numbers**: 25 killed in Ukraine, 224 dead off Mauritania,
  419–4 and 363–166 votes, €6.7BN, $4.2BN.
- **A UTC day timeline** and a **DATE CHECK strip** that names the
  near-miss stories from other days (Buffett 1 Dec, Aleutian quake
  30 Nov, …) so they are never mistaken for 3 December news.

Honest date tags throughout: the Kyiv strikes happened 2 Dec (toll
confirmed 3 Dec), Kim's visit ran 1–2 Dec (KCNA reported 3 Dec), and the
Soufia 1 boarding was 1 Dec (AP reported 3 Dec).

## How it runs

`main.py` is pure Python standard library. It only copies the
pre-rendered `entry.png` (1024×1024, under 1 MiB) to the output path:

```sh
python3 main.py /output/entry.png
```

`render.py` (Pillow, build-time only) draws `entry.png` from scratch.
