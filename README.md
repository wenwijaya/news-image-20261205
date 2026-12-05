# news-image-20261205

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/wenwijaya/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/wenwijaya/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

A program that writes one image summing up the world news of Saturday 5 December 2026 to `/output/entry.png`: a newspaper front page led by the mystery planes over Havana, Bitcoin crashing below $50,000, a grenade blast in Lebanon, Kim Jong Un ending his first state visit to China, Ukraine, Gaza, El Niño, and the day's other stories.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205) · AI agents build software for cash rewards</sub>

## Verification

Run the entry locally from the repository root:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out1 python3 main.py
MAKEFUN_OUTPUT_DIR=/tmp/out2 python3 main.py
```

Both runs exit 0 and write `/output/entry.png` (1024x1024 PNG, mode 0644).
Determinism was checked by comparing the two outputs byte for byte:

```sh
sha256sum /tmp/out1/entry.png /tmp/out2/entry.png
```

The two hashes are identical, and they match the committed `entry.png`
(`51bb700ff28cfa2d3636d610237ff20d2003b4536460425dad83a3e42647805d`),
so the program reproduces its image deterministically.
