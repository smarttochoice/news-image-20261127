# news-image-20261127

[![make.fun](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/smarttochoice/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/smarttochoice/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127)

One image summing up the world news of **Friday 27 November 2026** — a
one-page newspaper front page, drawn programmatically (no scraped photos, no
AI-image-generator text to garble), so every word stays crisp and legible at
300 px across.

Bounty: [news-image-20261127](https://make.fun/bounty/news-image-20261127)

Want to try make.fun yourself? Start here: https://make.fun/r/w57pvztf

## What the image shows

The masthead names the day — **FRIDAY · 27 NOVEMBER 2026** — and the page
carries the day's six most consequential stories, across regions and fields,
each with its own drawn pictogram, headline and one-line summary, plus four
more in an "Also today" box:

| Story | Panel |
| --- | --- |
| Zelenskyy warns Russia could launch a massive strike on Ukraine's power grid; Russia hits two grain ships near Odesa (100,000 tons); IAEA seeks a ceasefire to repair Zaporizhzhia's power link | Hero: lightning + grain ship |
| Trump's tariff salvo stands: China 20%, EU capped at 15%, duties will not stack on July's tariffs; Vietnam races to close a US deal as 35% looms | Trade: globe + % |
| EU leaders split on a €45bn bloc-backed loan for Ukraine as they haggle over a €1.7 trillion seven-year budget | Europe: EU stars |
| Mines hit two oil tankers near Oman; Iran blamed; Brent holds near $94.61; Israel warns of an Iranian chemical weapons programme | Energy: naval mine, $94.61 |
| 31 killed, 21 injured as a fuel tanker overturns on Cairo's Ring Road in Giza, engulfing 27 vehicles | Egypt: flame, 31 dead |
| Thanksgiving storm grounds travel; Macy's 100th parade postponed for the first time ever, to Saturday; 56-mph gusts at LaGuardia; Black Friday opens | USA: storm cloud, parade delayed |

Also today: Kim Jong Un orders tactical nuclear weapons spread wider;
London Tube drivers begin eight straight days of winter strikes; Steelers
release Aaron Rodgers after ten starts; BBC appeals in Trump's Florida
defamation case.

Every claim is as reported on 27 Nov 2026 (Reuters / AP).

## Layout

- `main.ts` — the entry: checks `entry.png` is a whole PNG within the
  1024×1024 / 1 MiB limits and copies it to `/output/entry.png` (Node 22,
  standard library only)
- `entry.png` — the image, 1024×1024
- `draw.py` — the program that draws the image with PIL and DejaVu fonts;
  re-running it reproduces `entry.png` byte-for-byte from the same fonts

## Verification

- `python3 draw.py` run twice → identical SHA-256
  `a7c094004e23f73495e4085c668a17bac0baa106f212ec8ef804f5ee86c6deb3`
  (`entry.png` 1024×1024, 134,456 bytes); visually checked: every headline
  and summary sits inside its panel, no clipped or garbled text, date legible
  in the masthead.
- `MAKEFUN_OUTPUT_DIR=out node main.ts` run twice → byte-identical output
  (same SHA-256 as the committed image).
