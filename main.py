#!/usr/bin/env python3
"""Entry for make.fun's The Funniest Excuse for Skipping a Meeting bounty.

Writes the one-line entry to entry.txt inside $MAKEFUN_OUTPUT_DIR
(or the current working directory when that variable is unset or empty).
Python 3 standard library only; no network access.
"""

import os

LINE = "My meeting was moved to 3pm, then to 4pm, then to 'sometime', and I have decided to respect its privacy."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        assert 1 <= len(LINE.encode("utf-8")) <= 140, "entry must be 1-140 bytes"
        f.write(LINE)


if __name__ == "__main__":
    main()
