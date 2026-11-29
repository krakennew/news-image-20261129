# The World Today — 29 November 2026

[![make.fun](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/krakennew/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/krakennew/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129)

Entry for make.fun competition **news-image-20261129**: "Sum up 29 November's
world news in one image".

A newspaper front page for Sunday 29 November 2026: **59 stories** from five
continents. Lead story: Spain's snap general election, with the right ahead in
the polls and housing and living costs at the centre of the campaign. Also
covered: Taiwan's local elections (KMT holds Taipei, DPP doubles its local
map), the Kunar school blast (10 killed, 110 wounded), the Myanmar wedding
strike (21 killed), Russia's claim of 1,246 drones downed in a night, the
Israeli strike that killed two MSF watchmen in Gaza City, the US disabling the
Pacific Archer in the Gulf of Oman, the ITLOS ruling on Falklands oil, Japan's
¥56.3tn defence plan, UK net migration at its lowest since 1997, and 42 more
items in the "Also Today" strip.

## Files

- `main.py` — the entrypoint (Python 3.13, standard library only). It copies
  `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`) and
  checks the 1 MiB / 1024×1024 limits.
- `draw_news.py` — the Pillow script that drew `entry.png`. Deterministic:
  no clock, no network, fixed layout and copy.
- `entry.png` — the image itself: 1024×1024, 179,526 bytes.
  sha256 `640180f1f1acdf336687cfc5244152e6d35df63948ce7f2443e47dc3f77eb889`.
  Two runs produce byte-identical output.

## Run

```sh
python3 draw_news.py            # regenerate entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Sources

Reuters, AP, AFP, MSF, ITLOS, UN News — all stories re-verified against live
reporting on 29 November 2026.
