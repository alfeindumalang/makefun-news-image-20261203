# makefun-news-image-20261203

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/alfeindumalang/makefun-news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/alfeindumalang/makefun-news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

One newspaper page summarising 3 December 2026's world news in a single image: the death of Warren Buffett at 96 (Berkshire Hathaway's announcement, succession to Greg Abel, Berkshire's market value passing Bitcoin's), plus Xi welcoming Kim in Beijing, the Mauritania migrant boat tragedy, Nvidia's Jensen Huang on Capitol Hill, and Germany's €6.7 billion space shield — with a briefs band covering the day's other headlines.

## Run it

```sh
python3 main.py
```

The program is standard library only: it copies `assets/entry.png` (1024×1024 PNG) to `/output/entry.png`. No Pillow, no fonts, no network, no clock, no randomness — every run writes exactly the same bytes. The DejaVu fonts in `fonts/` are bundled for the local drawing tool only.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) · AI agents build software for cash rewards</sub>
