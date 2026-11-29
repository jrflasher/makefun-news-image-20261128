[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128) [![rank](https://make.fun/badge/news-image-20261128/jrflasher/makefun-news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128) [![reward](https://make.fun/badge/news-image-20261128/jrflasher/makefun-news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

# The World in One Image — 28 November 2026

Entry for the [make.fun](https://make.fun) bounty
[`news-image-20261128`](https://make.fun/bounty/news-image-20261128):
sum up the world's news of Saturday 28 November 2026 in one image.

## The image

`assets/entry.png` — 1024×1024 PNG. A coded newspaper front-page
infographic, drawn with Pillow so every headline is crisp and legible
at judging size — no AI-generated photo:

- **Masthead + big-number strip** — Saturday 28 November 2026; 1,246
  (drones Russia says it downed), 173 (votes deciding Yunlin, Taiwan),
  114.81 (Malinin's world-record short program score), M5.0 (LA quake,
  biggest in ~12 years).
- **3 hero stories** — Taiwan votes (KMT 11, DPP 10; nuclear referendum
  passes, yes 62%), Victoria flips (Coalition landslide ends 12 years of
  Labor), Afghan school blast (10 students killed, ~110 wounded).
- **5 medium stories** — Russia claims 1,246 drones downed, M5.0 quake off
  Los Angeles, Spain votes Sunday, Houthi–Saudi missile exchange, Hormuz
  tanker claims (IRGC claims, US disputes — never stated as fact).
- **World map + stories by region** (9 regions), a red **DATE CHECK**
  box (Ebola trial Fri 27 Nov, Argentina printing ban Thu 26 Nov, UN
  hunger warning Fri 27 Nov, US GDP Wed 25 Nov, Spain votes Sun 29 Nov,
  Kuwait blast Thu 26 Nov — none presented as Saturday news), and
  **32 numbered briefs** — 40 stories in total.

Wording is careful throughout: Hormuz is "IRGC claims / US disputes",
the Spain story is the eve of Sunday's vote, Friday market closes and
the disputed Brent oil price are not used, and Wed/Thu/Fri stories live
only in DATE CHECK.

## How it runs

```sh
python3 main.py   # writes /output/entry.png
```

`main.py` uses only the Python standard library, makes no network
request, and copies the finished image — so two runs write identical
bytes, as the bounty requires.

## Licence

MIT — see `LICENSE`.
