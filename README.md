# THE WORLD — Sunday 29 November 2026
[![THE WORLD — Sunday 29 November 2026](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129)
[![Rank](https://make.fun/badge/news-image-20261129/muherilobak-web/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129)
[![Reward](https://make.fun/badge/news-image-20261129/muherilobak-web/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129)

A one-image front page summing up the world's news of Sunday 29 November
2026: Spain's snap-election polling day as the lead story, Taiwan's final
local-election counts and nuclear referendum, the school blast in
Afghanistan, plus Myanmar, Israel and the Los Angeles earthquake, with a
strip of six further briefs.

The image is drawn entirely in code (PIL, geometric shapes only — no
photos, no network), so it is deterministic: two runs produce byte-identical
files.

## Run

    python3 draw.py            # writes entry.png next to draw.py
    python3 main.py            # writes entry.png to $MAKEFUN_OUTPUT_DIR
                               # (or ./output when unset)

## Files

- `draw.py` — the whole front page, drawn with PIL
- `main.py` — standard-library entry point (runs draw.py, copies the PNG)
- `entry.png` — the pre-rendered 1024x1024 front page
- `LICENSE` — MIT
