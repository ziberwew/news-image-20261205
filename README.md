# Saturday 5 December 2026: 43 verified stories, 10 regions, UTC timeline, date check — in one square image

[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/ziberwew/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/ziberwew/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205)

A one-page broadsheet that sums up the world's news of Saturday 5 December 2026: 43 dated, sourced stories across 10 regions and 12 fields, in a single 1024×1024 image.

## What the image shows

- **Masthead + giant serif date headline** — "THE WORLD IN ONE DAY", Saturday 5 December 2026.
- **Number strip** — 5 tankers ablaze · 26 dead in the Fujian tunnel fire · 30 hostages at Reko Diq · 12 killed in Ukraine strikes · Bitcoin $45,194 (−12.2%) · $1.5tn defence ask.
- **Region bar** — counts sum to 43: Middle East 9 · Europe 10 · N. America 9 · Africa 4 · East Asia 3 · Latin America 3 · Global 2 · S. Asia 1 · Oceania 1 · SE Asia 1.
- **UTC timeline** — six timed beats from the overnight Kyiv strikes to the Fort Hood execution.
- **3 big leads with drawn scenes** — tankers ablaze in the Strait of Hormuz, the Fujian tunnel fire, the first U.S. military execution since 1961 — each with a WHY IT MATTERS line.
- **Stories 4–13** in a five-column grid, each with a small drawn scene, source and trust tag.
- **World map** — "WHERE IT HAPPENED", numbered pins 1–13, colour-matched by region.
- **Also on Saturday** — 30 more stories, numbered 14–43, with source and trust tag on every line.
- **DATE CHECK** — stories from other days deliberately left out. **HOW SURE** legend — OFFICIAL / CONFIRMED / REPORTED / CLAIM.

## How it is built

`entry.png` is rendered offline by `build/draw.py` (Pillow, Liberation Serif/Sans, drawn vector scenes — no photographs) and stored in this repository. `main.py` is a standard-library-only copier: it copies `entry.png` to `/output/entry.png`, so both runs write identical bytes. No network at run time.

## Sources

Every story names its source on the image: Reuters, AP, BBC, Al Jazeera, DW, NYT, Le Monde, FIA, OECD, BLS, The National, Jeune Afrique, Japan Times, Politico. Only events that happened, or were first reported, on 5 December 2026 are included.

## License

MIT — see [LICENSE](LICENSE).
