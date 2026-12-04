# 3 December 2026 — the world's news in one image

Entry for the make.fun bounty
[“Sum up 3 December's world news in one image”](https://make.fun/bounty/news-image-20261203)
($100 total, 50 places paid; deadline 5 December 2026, 08:00 Beijing time).

## The image

`entry.png` (1024 × 1024, 127,884 bytes) is a newspaper front page
summing up Thursday 3 December 2026 in six stories:

1. **Lead — Iran war:** an oil tanker explodes and catches fire after
   hitting a sea mine while leaving the Strait of Hormuz.
2. **Ukraine:** a Russian strike hits a Kyiv shopping centre, killing
   at least 4 in Obolon.
3. **Markets:** Bitcoin crashes below $55,000 to $50,900, down over 14%
   in a day.
4. **Nepal:** 3,915 people missing since August's floods are declared dead.
5. **Gaza:** winter storms flood or damage 20,000 tents.
6. **Europe / Israel / Climate:** Berlin summons Russia's ambassador;
   Israel PM-elect Eisenkot's coalition bid revives against Netanyahu;
   November ran ~2.05 °C above pre-industrial levels, a monthly record.

Sources: Reuters, AP, Just Security Early Edition, 3 December 2026.

## How it is built

`generate_entry.py` (kept alongside this repo, not part of the
submission) draws the image with Pillow from fixed text and geometry —
no randomness, no network. `main.py` copies the resulting `entry.png`
to `/output/entry.png` byte-for-byte, so the program runs twice and
writes the same bytes both times, with no network access.

## Licence

MIT — see `LICENSE`.
