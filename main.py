#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes exactly one line -- a bold, checkable prediction for crypto and AI
in 2027 -- to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

LINE = (
    "By 31 December 2027, a token launched by an AI with no human founder "
    "will rank in the top 10 cryptocurrencies by market cap."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
