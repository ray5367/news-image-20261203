# The World — 3 December 2026 in one image

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/ray5367/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/ray5367/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

A newspaper front page that sums up the world's news of Thursday, 3 December 2026: Kim Jong Un's state visit to Beijing, the Epstein Files Transparency Act II passing Congress, the Supreme Court's divided hearing on AR-15 bans, Russian attacks on Kyiv, Brent crude above $96, plus Bougainville, Nvidia and Spotify Wrapped in the "Also Today" strip.

The image is drawn at build time by `gen_image.py` (Pillow, drawn shapes only — no photos) and committed as `entry.png`. The program itself is deterministic: `main.py` just copies `entry.png` to the output directory, so both runs write identical bytes, with no network.

## How to run

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

That writes `out/entry.png` (1024×1024 PNG).

Built for the [make.fun](https://make.fun/) news-image-20261203 bounty.
