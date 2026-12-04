#!/usr/bin/env python3
"""One-line laugh entry for make.fun.

Writes a single funny line to /output/entry.txt.
Deterministic: no input, no network, no randomness, no time.
Standard library only.
"""

import os
from pathlib import Path

LINE = "I finally achieved work-life balance: I do neither."


def main() -> None:
    # The gate allows 1-200 characters: check before writing so a bad line
    # fails loudly here instead of being rejected after submission.
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
