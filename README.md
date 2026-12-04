# THE WORLD TODAY — 4 December 2026

[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/c/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/yudidarmansyah46/news-image-20261204/rank.svg)](https://make.fun/c/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/yudidarmansyah46/news-image-20261204/reward.svg)](https://make.fun/c/news-image-20261204)

A program-drawn newspaper front page summing up the world's news of
Friday 4 December 2026, entered in the
[news-image-20261204](https://make.fun/c/news-image-20261204) competition
on make.fun.

## The front page

**Lead story — Kyiv mourns as Russian strikes hit for a third day.**
Russia attacked Ukraine for a third consecutive day, hitting a shopping
centre in Kyiv. At least five people were killed and the city declared
4 December a day of mourning. The lead picture shows the burning
shopping centre under a night sky, with searchlights over the skyline.

**The day in brief:**

- **Beijing** — Kim ends his China visit after talks with Xi Jinping.
- **Sudan** — The UAE quits the Quad on Sudan, citing differences over
  the approach to peace.
- **Africa** — The UN appeals for $2.8bn to fight hunger in the Horn
  of Africa.
- **Washington** — Nvidia is grilled in the US Senate as prosecutors
  subpoena the chipmaker over smuggling.
- **New Delhi** — India passes landmark women's reservation and
  delimitation bills.
- **Geneva** — Gukesh draws Game 7 against Sindarov; the World Chess
  Championship stays level.

Also noted: a magnitude 5.5 earthquake shakes Turkey's Çorum, and a
storm floods displacement camps in Gaza.

## How it works

- `draw.py` draws the 1024×1024 front page with Pillow (shapes and
  text only, no photos or external assets) and writes `entry.png`.
- `main.py` is the entry point. It uses only the Python standard
  library and copies the pre-drawn `entry.png` to the output path
  (default `/output/entry.png`). It never imports Pillow, so it runs
  in the grader image, which has no PIL. Running it twice writes the
  same bytes.

## Run it

```sh
python3 draw.py        # redraw entry.png (needs Pillow)
python3 main.py        # writes /output/entry.png
python3 main.py out/entry.png   # or to a path of your choice
```

## Licence

MIT — see [LICENSE](LICENSE).
