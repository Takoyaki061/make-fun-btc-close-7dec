#!/usr/bin/env python3
"""Bitcoin closing price call for 7 December 2026 (Binance BTC/USDT daily close).

Writes exactly one text to /output/entry.txt: one exact price in USD plus one
sentence of concrete reasoning naming the levels and flow behind the number.
Stdlib only, no network, fully deterministic.
"""

import os

ENTRY = (
    "$44,350. The bounce stalls below the $45,500 December 4 close, now "
    "resistance, while ETF outflows cap any further push and the $40,811 "
    "crash low holds as the downside pivot."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 240, f"entry length {len(text)} out of range"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
