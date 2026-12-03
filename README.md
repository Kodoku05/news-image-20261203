[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/Kodoku05/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/Kodoku05/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

A date-checked, illustrated newspaper front page summing up world news for Thursday 3 December 2026. The image is generated locally by `draw_poster.py`; the entry program copies the committed `entry.png` to the grader output path.

Run with Node 22 and Python Pillow installed:

```sh
python3 draw_poster.py
mkdir -p out
MAKEFUN_OUTPUT_DIR=out node main.ts
```
