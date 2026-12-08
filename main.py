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

FORECAST = (
    "SOL bottoms at $56.80: rejected twice at $63, the $58.68 floor "
    "cracks overnight and the slide retests the Dec 6 low of $56.49."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(FORECAST)


if __name__ == "__main__":
    main()
