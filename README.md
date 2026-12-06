# Sunday 6 December 2026 — The World in One Page

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/Tigapandax/news-image-20261206-akun1/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/Tigapandax/news-image-20261206-akun1/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

One 1024×1024 image summing up **Sunday 6 December 2026** world news:
**31 sourced stories** drawn as a dense front page — a world pin map, 31
numbered illustrated panels, a "by the numbers" box and a markets strip.

Top stories of the day:

- **Eisenkot's midnight deadline** — Israel's government-formation mandate
  expires Sunday with no majority in sight.
- **Marches in 45 Mexican cities** — Marea Mexicana demands election chiefs
  resign.
- **80,000 lose power in Luhansk** — energy sites hit across seven districts.
- **Bondi "We Are One" tonight** — tribute concert one year on.
- **Bitcoin slips below $44k** — $43,168 at 00:10 UTC.
- Plus: Hezbollah protests day six, Finland's Independence Day, Guinea-Bissau's
  missing election, Bolsonaro home from hospital, Hadjar on pole for the F1
  finale, the Euro 2028 draw, Derby Sunday, NFL Week 13, the college playoff
  bracket reveal, and finals from Nagpur to Guangzhou to Palembang.

Every story happened, or was first reported, on 6 December 2026. Sources,
dates and URLs for all 31 panels are in [SOURCES.md](SOURCES.md), including
the list of stories excluded after date-checking.

## Run it

```sh
node main.ts            # copies entry.png to /output/entry.png and verifies it
python3 draw.py         # redraw entry.png from scratch (Pillow)
```

`main.ts` checks the PNG signature and IHDR, dimensions ≤ 1024×1024 and size
≤ 1 MiB, then logs the SHA-256 of the output.

## Files

- `entry.png` — the 1024×1024 front page (≤ 1 MiB)
- `draw.py` — Pillow script that draws the page (masthead, pin map, panels)
- `main.ts` — entry runner: verify + copy to `/output/entry.png`
- `SOURCES.md` — per-panel sources with dates and URLs

---
Built for [make.fun](https://make.fun/?ref=ez8ygcr2&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206) · account 1 (@lucky-coyote-10)
