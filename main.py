#!/usr/bin/env python3
"""Prediction: Solana's Lowest Price in the Next 24 Hours -- make.fun entry (program/v1).

Writes one short Solana lowest-price call to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Deterministic: no network, no randomness, no
clock -- the same bytes on every run.

The call was researched at build time, 8 Dec 2026 (~22:10 WIB):
- SOL traded near $59-60 (Finnhub $59.15, CoinGecko ~$60.10), down ~3.5%
  in 24h; the 24h range was $58.68-$62.25.
- Rejected at $62-63 three sessions running: Dec 6 high $63.00, Dec 7
  high $62.97, Dec 8 high $62.25 -- sellers defend that band hard.
- Lows are still sliding: Dec 4 crash low $52.00, Dec 5 low $53.02,
  Dec 6 low $56.49, Dec 7 low $58.94; 7d -17%, 30d -30%.
- The call, $56.80, sits just above the Dec 6 low of $56.49: the
  $58.68 floor cracks overnight and the slide retests that level.
- Target: the next 24 hours, through the 9 Dec 2026 21:10 WIB deadline.

Gate: the text is 126 UTF-8 characters, inside the 1-180 range.
"""

import os

# Research levels (8 Dec 2026 ~22:10 WIB): SOL near $59-60, rejected at
# $62-63 three sessions running, 24h range $58.68-$62.25, Dec 6 low $56.49.
CALL_PRICE = "$56.80"
REJECTION_LEVEL = "$63"
FLOOR_LEVEL = "$58.68"
PRIOR_LOW = "$56.49"
PRIOR_LOW_DAY = "Dec 6"

FORECAST = (
    f"SOL bottoms at {CALL_PRICE}: rejected twice at {REJECTION_LEVEL}, "
    f"the {FLOOR_LEVEL} floor cracks overnight and the slide retests "
    f"the {PRIOR_LOW_DAY} low of {PRIOR_LOW}."
)


def main() -> None:
    # Gate self-check: one line, 1-180 UTF-8 chars, names one exact price.
    assert "\n" not in FORECAST, "entry must be a single line"
    assert 1 <= len(FORECAST.encode("utf-8")) <= 180, "entry outside 1-180 chars"
    assert FORECAST.count("$") >= 2, "entry must name a price with a reason"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(FORECAST)


if __name__ == "__main__":
    main()
