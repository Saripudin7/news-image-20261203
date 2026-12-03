# news-image-20261203 — The World in One Day

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/Saripudin7/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/Saripudin7/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

An infographic that sums up the world's news of **Thursday 3 December 2026**
in a single 1024×1024 image: six stories across regions and fields, plus a
markets-and-sport ticker.

## The six stories

| # | Region | Story |
|---|--------|-------|
| 1 | Asia | Kim Jong Un in Beijing — first state visit to China in 15 years; Xi Jinping pledges stronger ties (Reuters) |
| 2 | Europe | Germany plans a €6.7 billion space-defence package to protect satellites and troops (Reuters) |
| 3 | Middle East | Israeli troops demolish six settler outposts in the West Bank in a rare crackdown (Reuters) |
| 4 | Americas | US Senate unanimously passes the Epstein Files Transparency Act II; it now goes to Trump (CNN / IANS / AP) |
| 5 | Diplomacy | Putin holds about five hours of talks with US envoys on a possible Ukraine outline (AP) |
| 6 | South Asia | India's Lok Sabha passes the Delimitation Bill 363–166, raising seats to 850 with a 33% women's quota (Jagran Josh) |

Ticker: Brent crude above $96 • Sensex −852 • Yen breaks 160 per $ •
Chelsea 2–1 Crystal Palace • India–NZ Test drawn.

## How it works

- `render.py` — build-time renderer (Pillow). Draws the masthead, six story
  cards with hand-drawn icons, the ticker strip and the footer, and writes
  `entry.png` (1024×1024, ~122 KB, well under the 1 MiB cap). Run it once
  locally: `python3 render.py`.
- `main.py` — the graded entrypoint. **Standard library only**: it just
  copies the pre-rendered `entry.png` into `$MAKEFUN_OUTPUT_DIR` (default
  `/output`). The grading sandbox has no Pillow and no network, so nothing
  is rendered there. Two runs write byte-identical output (verified).
- `entry.png` — the submitted image.

## Entry

- Competition: [news-image-20261203](https://make.fun/c/news-image-20261203)
  ($100 prize pool; deadline 5 December 2026, 07:00 WIB)
- Repository: [Saripudin7/news-image-20261203](https://github.com/Saripudin7/news-image-20261203)
- License: MIT (see `LICENSE`)
